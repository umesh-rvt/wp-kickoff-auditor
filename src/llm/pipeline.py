from typing import List, Dict, Any
import logging
import json
from src.llm.client import LLMClient
from src.llm.prompts import SYSTEM_PROMPT_ARCHITECT, SYNTHESIS_PROMPT_TEMPLATE, SUMMARY_PROMPT_TEMPLATE
from src.report.schema import WPAuditReport
from src.utils.hashing import compute_hash

class AuditPipeline:
    def __init__(self, api_key: str):
        self.llm = LLMClient(api_key)

    def summarize_inputs(self, inputs: List[Dict[str, Any]]) -> List[str]:
        """Stage 1: Summarize each input document (optional optimization)."""
        summaries = []
        for inp in inputs:
            if inp.get("type") == "text_file":
                summaries.append(f"Source: {inp['name']}\nContent: {inp['content'][:20000]}...") 
            elif inp.get("type") == "image_url":
                 pass
        return summaries

    def run_audit(self, 
                  text_inputs: List[Dict[str, Any]], 
                  image_inputs: List[Dict[str, Any]],
                  user_preferences: Dict[str, Any]) -> Dict[str, Any]:
        """
        Stage 2: Final Synthesis
        Combines all inputs and generates the Pydantic-validated report.
        """
        
        # 1. Prepare Context
        combined_text = ""
        for item in text_inputs:
             combined_text += f"\n=== SOURCE: {item['name']} ===\n{item['content']}\n"

        # Add user preferences
        context_str = f"""
        User Preferences:
        - Project Type: {user_preferences.get('site_type')}
        - Build Style: {user_preferences.get('build_style')}
        - Strict Mode: {user_preferences.get('strict_mode')}
        - Manual Description: {user_preferences.get('manual_text')}
        """

        # 2. Construct Message Payload
        content_parts = []
        full_prompt = SYNTHESIS_PROMPT_TEMPLATE.format(
            summaries=combined_text,
            user_context=context_str
        )
        content_parts.append({"type": "text", "text": full_prompt})

        for img in image_inputs:
             content_parts.append(img)

        # 3. Generate & Validate (with retry)
        try:
            return self._generate_with_retry(content_parts)
        except Exception as e:
            logging.error(f"Pipeline failed: {e}")
            raise e

    def _generate_with_retry(self, content_parts: List[Dict[str, Any]], retries: int = 1) -> Dict[str, Any]:
        """Helper to retry generation if schema validation fails."""
        
        # Prepare schema for system prompt
        schema_json = json.dumps(WPAuditReport.model_json_schema(), indent=2)
        formatted_system_prompt = SYSTEM_PROMPT_ARCHITECT.format(json_schema=schema_json)
        
        for attempt in range(retries + 1):
            try:
                result = self.llm.generate_json(
                    system_prompt=formatted_system_prompt,
                    user_content=content_parts,
                    model_class=WPAuditReport
                )
                return result
            except Exception as e:
                logging.warning(f"Generation attempt {attempt + 1} failed: {str(e)}")
                if attempt == retries:
                    raise e
                # Optional: Append error message to prompt for next attempt to guide correction
                # For now, we just retry, as sometimes it's just a stochastic glitch.
                formatted_system_prompt += f"\n\nPrevious attempt failed with error: {str(e)}\nEnsure you strictly follow the JSON schema."
