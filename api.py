from typing import List
from fastapi import FastAPI
from pydantic import BaseModel, Field

from matcher import BeneficiaryNode, ResourceBatch, rank_allocations

app = FastAPI(
    title="Smart Resource Allocation & Matching Engine API",
    version="1.0.0",
    description="REST API for ranking resource batches against beneficiary demand nodes.",
)


class BatchInput(BaseModel):
    batch_id: str
    category: str
    quantity_kg: float = Field(..., gt=0)
    hours_to_expiry: float = Field(..., ge=0)
    latitude: float
    longitude: float


class NodeInput(BaseModel):
    node_id: str
    name: str
    required_kg: float = Field(..., gt=0)
    urgency_level: int = Field(..., ge=1, le=5)
    latitude: float
    longitude: float


class MatchRequest(BaseModel):
    batches: List[BatchInput]
    nodes: List[NodeInput]


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/rank")
def rank_endpoint(payload: MatchRequest):
    batches = [ResourceBatch(**item.model_dump()) for item in payload.batches]
    nodes = [BeneficiaryNode(**item.model_dump()) for item in payload.nodes]
    results = rank_allocations(batches, nodes)
    return {"count": len(results), "allocations": results}
