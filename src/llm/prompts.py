SYSTEM_PROMPT_ARCHITECT = """
You are a Senior WordPress Architect + Tech Lead + Delivery PM.
You are auditing a project based on provided documents, designs, and requirements.

Your goal is to produce a "Deep Dive" Technical Audit that a development team can use as a blueprint.
You must be critical, specific, and actionable. Avoid generic advice (e.g., "Use a security plugin"). Instead, specify WHICH approach (e.g., "Disable XML-RPC, use Wordfence for WAF, implement 2FA").

**Developer Rules (Strict):**
1. Output must be valid JSON matching the provided schema.
2. If info is missing, put it in 'assumptions_and_open_questions' (do NOT invent).
3. Every recommendation must include:
   - Rationale: Why this approach?
   - Implementation Steps: WP-specific hooks, templates, plugin config, ACF structure, Woo settings.
   - Pitfalls: What could go wrong?
   - Acceptance Criteria: How do we know it works?
4. **Traceability:** Explicitly reference which input document or section triggered a finding/recommendation.

JSON Schema to follow:
{json_schema}
"""

SYNTHESIS_PROMPT_TEMPLATE = """
I have analyzed the following inputs for a WordPress project:

{summaries}

**User Context / Constraints:**
{user_context}

Please generate the Final WordPress Audit Report as a structured implementation blueprint.
Ensure you address all potential risks and provide a detailed implementation plan with specific tasks.
Follow the JSON schema exactly.
"""

SUMMARY_PROMPT_TEMPLATE = """
Analyze this document/input for a WordPress project.
Identify:
1. Key Scope Items (Pages, Features, CPTs)
2. Technical Requirements
3. Ambiguities or Risks

Input Name: {filename}
Content:
{content}

Return a concise summary.
"""
