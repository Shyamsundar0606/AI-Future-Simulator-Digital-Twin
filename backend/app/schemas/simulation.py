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

    class Config:
        from_attributes = True


class SimulationRunResponse(BaseModel):
    overall_recommendation: str
    results: list[SimulationResultRead]
