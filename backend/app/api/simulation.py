from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.agents.orchestrator import SimulationOrchestrator
from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import Profile, Scenario, SimulationResult, User
from app.schemas.simulation import SimulationRequest, SimulationResultRead, SimulationRunResponse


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
    output = await orchestrator.run(profile, payload.selected_paths, custom_scenarios)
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
        .options(joinedload(SimulationResult.scenario))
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
        .options(joinedload(SimulationResult.scenario))
        .filter(SimulationResult.id == simulation_id, SimulationResult.user_id == current_user.id)
        .first()
    )
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Simulation not found")
    return result
