from typing import Dict, Any

def render_report_markdown(data: Dict[str, Any]) -> str:
    """Converts the JSON report into a structured Markdown string."""
    
    md = f"# WP Project Audit Report\n\n"
    
    # Overview
    ov = data.get('project_overview', {})
    md += f"## 1. Project Overview\n"
    md += f"**Type:** {ov.get('project_type')}\n\n"
    md += f"{ov.get('summary')}\n\n"
    
    # Architecture
    arch = data.get('architecture_decisions', {})
    md += f"## 2. Architecture Decisions\n"
    md += f"- **Strategy:** {arch.get('theme_strategy')}\n"
    md += f"- **Builder:** {arch.get('builder_strategy')}\n"
    md += f"- **Hosting:** {arch.get('hosting_recommendation')}\n\n"
    
    # Stack
    stack = data.get('recommended_stack', {})
    md += f"### Recommended Stack\n"
    md += f"**Core:** {', '.join(stack.get('core', []))}\n\n"
    md += f"**Plugins:** {', '.join(stack.get('plugins', []))}\n\n"
    
    # Findings
    md += f"## 3. Key Findings & Risks\n"
    for f in data.get('findings', []):
        md += f"### [{f.get('severity')}] {f.get('title')}\n"
        md += f"**Category:** {f.get('category')} | **Role:** {f.get('owner_role')}\n\n"
        md += f"{f.get('description')}\n\n"
        md += f"**Recommendation:** {f.get('recommendation')}\n\n"
        
    # Implementation
    impl = data.get('implementation_plan', {})
    md += f"## 4. Implementation Plan\n"
    for phase in impl.get('phases', []):
        md += f"### Phase {phase.get('phase_number')}: {phase.get('name')}\n"
        md += f"**Duration:** {phase.get('duration_estimate')}\n"
        md += "\n".join([f"- {d}" for d in phase.get('key_deliverables', [])])
        md += "\n\n"
        
    return md

def json_to_download(data: Dict[str, Any]) -> str:
    import json
    return json.dumps(data, indent=2)

