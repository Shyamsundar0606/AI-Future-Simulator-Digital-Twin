from datetime import datetime

from pydantic import BaseModel


class ScenarioInput(BaseModel):
    title: str
    description: str = ""
    category: str = "Career"


class SimulationRequest(BaseModel):
    selected_paths: list[str] = []
    custom_scenarios: list[ScenarioInput] = []


class ScenarioRead(BaseModel):
    id: int
    title: str
    description: str
    category: str
    created_at: datetime

    class Config:
        from_attributes = True


class RAGSourceRead(BaseModel):
    id: int
    simulation_result_id: int
    document_id: int
    filename: str
    category: str
    relevance: float
    chunk_text: str
    created_at: datetime

    class Config:
        from_attributes = True


class SimulationResultRead(BaseModel):
    id: int
    scenario_id: int
    user_id: int
    summary: str
    strengths: str
    weaknesses: str
    opportunities: str
    risks: str
    skill_gaps: str
    roadmap_7_days: str
    roadmap_30_days: str
    roadmap_6_months: str
    roadmap_2_years: str
    score: float
    created_at: datetime
    scenario: ScenarioRead
    rag_sources: list[RAGSourceRead] = []

    class Config:
        from_attributes = True


class SimulationRunResponse(BaseModel):
    overall_recommendation: str
    results: list[SimulationResultRead]


class AgentActivityRead(BaseModel):
    id: int
    user_id: int
    simulation_result_id: int
    agent_name: str
    step_order: int
    status: str
    action: str
    input_summary: str
    output_summary: str
    started_at: datetime
    completed_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class DashboardSummary(BaseModel):
    total_simulations: int
    best_scoring_path: SimulationResultRead | None
    average_score: float
    latest_simulation: SimulationResultRead | None
    recent_simulations: list[SimulationResultRead]
    recent_agent_activities: list[AgentActivityRead]
