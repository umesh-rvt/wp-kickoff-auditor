from typing import List, Optional, Dict, Literal, Union
from pydantic import BaseModel, Field

# --- Shared Models ---

class Risk(BaseModel):
    category: str
    description: str
    impact: Literal["Low", "Medium", "High", "Critical"]
    mitigation: str
    owner: str = Field(..., description="e.g. 'DevOps', 'Backend Dev'")

class Finding(BaseModel):
    id: str
    category: Literal["Scope", "Architecture", "Performance", "Security", "SEO", "Accessibility", "Code Quality", "UX/UI"]
    title: str
    severity: Literal["Low", "Medium", "High", "Critical"]
    evidence: str = Field(..., description="Which input file/section triggered this finding")
    description: str
    recommendation: str
    implementation_steps: List[str]
    time_cost_range: str = Field(..., description="e.g. '2-4 hours'")
    owner_role: Literal["Backend Dev", "Frontend Dev", "Designer", "Project Manager", "DevOps", "Content"]

class Task(BaseModel):
    name: str
    role: str
    complexity: Literal["Low", "Medium", "High"]
    estimated_hours: str
    acceptance_criteria: List[str]

class Phase(BaseModel):
    phase_number: int
    name: str
    duration_estimate: str
    key_deliverables: List[str]
    tasks: List[Task]
    dependencies: List[str] = []

class ArchitectureDecision(BaseModel):
    decision_title: str
    recommendation: str
    rationale: str
    implementation_steps: List[str]
    pitfalls: str
    acceptance_criteria: List[str]
    risk_level: Literal["Low", "Medium", "High"]

# --- Report Sections ---

class ProjectOverview(BaseModel):
    summary: str
    project_type: str
    key_goals: List[str]
    target_audience: str

class ScopeBreakdown(BaseModel):
    pages: List[str]
    features: List[str]
    integrations: List[str]

class ContentModel(BaseModel):
    custom_post_types: List[Dict[str, str]] = Field(..., description="List of CPTs with brief desc")
    taxonomies: List[Dict[str, str]] = Field(..., description="List of Taxonomies with brief desc")
    acf_field_groups: List[Dict[str, str]] = Field(..., description="Suggested Field Groups")

class ArchitectureStrategy(BaseModel):
    decisions: List[ArchitectureDecision]
    hosting_recommendation: str

class TechStack(BaseModel):
    core: List[str]
    plugins: List[str]
    dev_tools: List[str]

class QAStrategy(BaseModel):
    test_types: List[str]
    browser_support: List[str]
    acceptance_criteria: List[str]

class ClientCommunication(BaseModel):
    scope_clarification_email_draft: str
    required_assets_checklist: List[str]
    handover_checklist: List[str]

# --- Root Model ---

class WPAuditReport(BaseModel):
    project_overview: ProjectOverview
    assumptions_and_open_questions: List[str]
    scope_breakdown: ScopeBreakdown
    content_model: ContentModel
    architecture_decisions: ArchitectureStrategy
    recommended_stack: TechStack
    implementation_plan: List[Phase]
    risk_register: List[Risk]
    performance_plan: List[str]
    security_plan: List[str]
    seo_and_accessibility_plan: List[str]
    qa_test_plan: QAStrategy
    deployment_and_ops: List[str]
    estimates: Dict[str, str] = Field(..., description="Cost/Time estimates by phase or role")
    client_ready_outputs: ClientCommunication
