from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import ActionProposal
from app.services.actions import propose_replenishment, decide_action
from app.api.deps import require_api_key

router = APIRouter(prefix="/api/v1/actions", tags=["human-approval"])

class DecisionRequest(BaseModel):
    decision: str
    actor: str = Field(min_length=2, max_length=120)
    note: str = Field(default="", max_length=1000)

@router.post("/propose", dependencies=[Depends(require_api_key)])
def propose(sku: str, db: Session = Depends(get_db)):
    try:
        p = propose_replenishment(db, sku)
        return {"id": p.id, "sku": p.sku, "recommended_units": p.recommended_units,
                "rationale": p.rationale, "status": p.status}
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@router.get("")
def list_actions(db: Session = Depends(get_db)):
    rows = db.query(ActionProposal).order_by(ActionProposal.id.desc()).all()
    return [{"id": p.id, "sku": p.sku, "recommended_units": p.recommended_units,
             "rationale": p.rationale, "status": p.status, "decided_by": p.decided_by,
             "decision_note": p.decision_note} for p in rows]

@router.post("/{proposal_id}/decision", dependencies=[Depends(require_api_key)])
def decision(proposal_id: int, payload: DecisionRequest, db: Session = Depends(get_db)):
    try:
        p = decide_action(db, proposal_id, payload.decision.upper(), payload.actor, payload.note)
        return {"id": p.id, "status": p.status, "decided_by": p.decided_by}
    except ValueError as exc:
        raise HTTPException(400, str(exc))
