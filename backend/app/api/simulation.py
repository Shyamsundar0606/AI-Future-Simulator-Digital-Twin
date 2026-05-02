from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from app.agents.orchestrator import SimulationOrchestrator
from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import AgentActivity, Profile, Scenario, SimulationRAGSource, SimulationResult, User
from app.schemas.simulation import (
    AgentActivityRead,
    DashboardSummary,
    SimulationRequest,
    SimulationResultRead,
    SimulationRunResponse,
)


router = APIRouter(tags=["simulation"])
orchestrator = SimulationOrchestrator()


@router.post("/simulate", response_model=SimulationRunResponse)
async def simulate(
    payload: SimulationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SimulationRunResponse:
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Create a profile before simulating")

    custom_scenarios = [item.model_dump() for item in payload.custom_scenarios]
    output = await orchestrator.run(profile, payload.selected_paths, custom_scenarios, db=db, user_id=current_user.id)
    saved_results = []
    for scenario_data, result_data in zip(output["scenarios"], output["results"]):
        scenario = Scenario(user_id=current_user.id, **scenario_data)
        db.add(scenario)
        db.flush()
        result = SimulationResult(
            user_id=current_user.id,
            scenario_id=scenario.id,
            summary=result_data["summary"],
            strengths=result_data["strengths"],
            weaknesses=result_data["weaknesses"],
            opportunities=result_data["opportunities"],
            risks=result_data["risks"],
            skill_gaps=result_data["skill_gaps"],
            roadmap_7_days=result_data["roadmap_7_days"],
            roadmap_30_days=result_data["roadmap_30_days"],
            roadmap_6_months=result_data["roadmap_6_months"],
            roadmap_2_years=result_data["roadmap_2_years"],
            score=float(result_data["score"]),
        )
        db.add(result)
        db.flush()
        for activity_data in result_data.get("activities", []):
            db.add(
                AgentActivity(
                    user_id=current_user.id,
                    simulation_result_id=result.id,
                    **activity_data,
                )
            )
        for source in result_data.get("rag_sources", []):
            db.add(
                SimulationRAGSource(
                    simulation_result_id=result.id,
                    document_id=source.get("document_id"),
                    filename=source.get("filename", "Local knowledge"),
                    category=source.get("category", "General Career"),
                    relevance=float(source.get("relevance", 0)),
                    chunk_text=source.get("chunk_text", ""),
                )
            )
        saved_results.append(result)
    db.commit()
    for result in saved_results:
        db.refresh(result)
    return SimulationRunResponse(overall_recommendation=output["overall_recommendation"], results=saved_results)


@router.get("/simulations", response_model=list[SimulationResultRead])
def list_simulations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[SimulationResult]:
    return (
        db.query(SimulationResult)
        .options(joinedload(SimulationResult.scenario), joinedload(SimulationResult.rag_sources))
        .filter(SimulationResult.user_id == current_user.id)
        .order_by(SimulationResult.created_at.desc())
        .all()
    )


@router.get("/simulations/{simulation_id}", response_model=SimulationResultRead)
def get_simulation(
    simulation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> SimulationResult:
    result = (
        db.query(SimulationResult)
        .options(joinedload(SimulationResult.scenario), joinedload(SimulationResult.rag_sources))
        .filter(SimulationResult.id == simulation_id, SimulationResult.user_id == current_user.id)
        .first()
    )
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Simulation not found")
    return result


@router.get("/simulations/{simulation_id}/activities", response_model=list[AgentActivityRead])
def get_simulation_activities(
    simulation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[AgentActivity]:
    result = (
        db.query(SimulationResult)
        .filter(SimulationResult.id == simulation_id, SimulationResult.user_id == current_user.id)
        .first()
    )
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Simulation not found")
    return (
        db.query(AgentActivity)
        .filter(
            AgentActivity.simulation_result_id == simulation_id,
            AgentActivity.user_id == current_user.id,
        )
        .order_by(AgentActivity.step_order.asc(), AgentActivity.created_at.asc())
        .all()
    )


@router.get("/dashboard/summary", response_model=DashboardSummary)
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> DashboardSummary:
    base_query = (
        db.query(SimulationResult)
        .options(joinedload(SimulationResult.scenario), joinedload(SimulationResult.rag_sources))
        .filter(SimulationResult.user_id == current_user.id)
    )
    recent_simulations = base_query.order_by(SimulationResult.created_at.desc()).limit(6).all()
    total = db.query(func.count(SimulationResult.id)).filter(SimulationResult.user_id == current_user.id).scalar() or 0
    average = db.query(func.avg(SimulationResult.score)).filter(SimulationResult.user_id == current_user.id).scalar() or 0
    best = base_query.order_by(SimulationResult.score.desc(), SimulationResult.created_at.desc()).first()
    latest = recent_simulations[0] if recent_simulations else None
    recent_activities = []
    if latest:
        recent_activities = (
            db.query(AgentActivity)
            .filter(
                AgentActivity.user_id == current_user.id,
                AgentActivity.simulation_result_id == latest.id,
            )
            .order_by(AgentActivity.step_order.asc(), AgentActivity.created_at.asc())
            .all()
        )
    return DashboardSummary(
        total_simulations=total,
        best_scoring_path=best,
        average_score=round(float(average), 1),
        latest_simulation=latest,
        recent_simulations=recent_simulations,
        recent_agent_activities=recent_activities,
    )
