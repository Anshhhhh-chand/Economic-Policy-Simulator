from fastapi import APIRouter, Body, HTTPException, status
from typing import List
from bson import ObjectId
from ..models import Simulation, SimulationRun
from ...core.database import db_handler
from ...simulation.simulation_engine import SimulationEngine

router = APIRouter()

@router.post("/", response_model=Simulation)
async def create_simulation(simulation: Simulation = Body(...)):
   
    sim_dict = simulation.model_dump(by_alias=True, exclude_none=True)
    new_sim = await db_handler.db["simulations"].insert_one(sim_dict)
    created_sim = await db_handler.db["simulations"].find_one({"_id": new_sim.inserted_id})
    return created_sim

@router.get("/", response_model=List[Simulation])
async def list_simulations():
    simulations = await db_handler.db["simulations"].find().to_list(1000)
    return simulations

@router.post("/{simulation_id}/run", response_model=SimulationRun)
async def run_simulation(simulation_id: str):
    try:
        obj_id = ObjectId(simulation_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid simulation ID format")

    sim_config = await db_handler.db["simulations"].find_one({"_id": obj_id})
    if sim_config is None:
        raise HTTPException(status_code=404, detail=f"Simulation {simulation_id} not found")

    policy_ids = [ObjectId(pid) for pid in sim_config.get("policy_ids", [])]
    policies = await db_handler.db["policies"].find({"_id": {"$in": policy_ids}}).to_list(len(policy_ids))

    engine = SimulationEngine(
        agent_config=sim_config["agent_config"],
        policies=policies,
        num_timesteps=100
    )
    results = engine.run_simulation()

    run_data = {"simulation_id": simulation_id, "timestep_data": results}
    new_run = await db_handler.db["simulation_results"].insert_one(run_data)
    created_run = await db_handler.db["simulation_results"].find_one({"_id": new_run.inserted_id})
    return created_run

@router.get("/{simulation_id}/results", response_model=List[SimulationRun])
async def get_simulation_results(simulation_id: str):
    results = await db_handler.db["simulation_results"].find({"simulation_id": simulation_id}).to_list(1000)
    if not results:
        raise HTTPException(status_code=404, detail=f"No results found for simulation {simulation_id}")
    return results