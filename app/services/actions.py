import math
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.db.models import RiskSnapshot, ActionProposal

def propose_replenishment(db: Session, sku: str):
    risk = db.query(RiskSnapshot).filter(RiskSnapshot.sku == sku).order_by(RiskSnapshot.id.desc()).first()
    if not risk:
        raise ValueError("No risk snapshot found for SKU. Refresh analytics first.")
    # Simple transparent target: lead-time demand + 7-day buffer, less current stock inferred from cover.
    lead_days = max(1, int(round(risk.supplier_lead_days)))
    target_days = lead_days + 7
    target_stock = risk.forecast_daily_demand * target_days
    estimated_stock = risk.forecast_daily_demand * risk.days_of_cover
    units = max(0, math.ceil(target_stock - estimated_stock))
    proposal = ActionProposal(
        sku=sku, recommended_units=units,
        rationale=f"Target coverage {target_days} days; estimated stock {estimated_stock:.1f}; "
                  f"forecast demand {risk.forecast_daily_demand:.1f}/day; risk {risk.risk_level}. "
                  "This is a recommendation only and requires human review."
    )
    db.add(proposal)
    db.commit()
    db.refresh(proposal)
    return proposal

def decide_action(db: Session, proposal_id: int, decision: str, actor: str, note: str):
    proposal = db.query(ActionProposal).filter(ActionProposal.id == proposal_id).first()
    if not proposal:
        raise ValueError("Proposal not found.")
    if proposal.status != "PENDING":
        raise ValueError("Only pending proposals can be decided.")
    if decision not in {"APPROVED", "REJECTED"}:
        raise ValueError("Decision must be APPROVED or REJECTED.")
    proposal.status = decision
    proposal.decided_by = actor
    proposal.decision_note = note
    proposal.decided_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(proposal)
    return proposal
