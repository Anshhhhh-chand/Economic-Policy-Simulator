from fastapi import APIRouter, Body, HTTPException, status
from typing import List
from bson import ObjectId
from ..models import Policy
from ...core.database import db_handler

router = APIRouter()

@router.post("/", response_model=Policy)
async def create_policy(policy: Policy = Body(...)):
   
    policy_dict = policy.model_dump(by_alias=True, exclude_none=True)
    new_policy = await db_handler.db["policies"].insert_one(policy_dict)
    created_policy = await db_handler.db["policies"].find_one({"_id": new_policy.inserted_id})
    return created_policy

@router.get("/", response_model=List[Policy])
async def list_policies():
    policies = await db_handler.db["policies"].find().to_list(1000)
    return policies