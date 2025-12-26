import openai
import json
import logging
from typing import Dict, Any, List, Optional, Union
from src.config import DEFAULT_MODEL, TEMPERATURE, MAX_TOKENS
from src.utils.errors import LLMGenerationError
from src.report.schema import WPAuditReport

class LLMClient:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)

    def generate_json(self, 
                     system_prompt: str, 
                     user_content: Union[str, List[Dict[str, Any]]], 
                     model_class: Any = None) -> Dict[str, Any]:
        """
        Generates JSON response from OpenAI. 
        If model_class is provided (Pydantic), it validates the output.
        """
        try:
            messages = [{"role": "system", "content": system_prompt}]
            
            if isinstance(user_content, str):
                messages.append({"role": "user", "content": user_content})
            else:
                messages.append({"role": "user", "content": user_content})

            response = self.client.chat.completions.create(
                model=DEFAULT_MODEL,
                messages=messages,
                temperature=TEMPERATURE,
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            if not content:
                raise LLMGenerationError("Empty response from LLM")

            data = json.loads(content)
            
            # If a Pydantic model is provided, validate/parse
            if model_class:
                return model_class.model_validate(data).model_dump()
            
            return data

        except json.JSONDecodeError:
            raise LLMGenerationError("LLM returned invalid JSON")
        except Exception as e:
            logging.error(f"LLM Error: {e}")
            raise LLMGenerationError(f"LLM generation failed: {str(e)}")

