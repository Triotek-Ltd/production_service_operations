"""Action handler seed for service_order:archive."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "service_order"
ACTION_ID = "archive"
ACTION_RULE: dict[str, Any] = {'allowed_in_states': ['draft', 'scheduled', 'in_service', 'completed', 'billed'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'receive a service request, schedule resources, deliver the service, confirm completion, and collect service feedback', 'actors': ['service coordinator', 'assigned technician or team', 'customer', 'supervisor'], 'start_condition': 'a customer service request or order is received', 'ordered_steps': ['Create the service order and confirm requirements.', 'Deliver the service.', 'Bill and close the service order where applicable.'], 'primary_actions': ['create', 'schedule', 'start', 'complete', 'bill', 'close'], 'primary_transitions': ['service_order: draft -> scheduled', 'service_order: scheduled -> in_service -> completed', 'service_order: completed -> billed -> closed'], 'downstream_effects': ['service history feeds billing, customer support, quality review, and continuous improvement', 'consulting narratives', 'backend implementation walkthroughs', 'demo scripts', 'operational manuals', 'financial reporting', 'inventory management', 'warehouse operations', 'quality control', 'sales forecasting'], 'action_actors': {'create': ['service coordinator'], 'close': ['supervisor'], 'archive': ['supervisor']}}

def handle_archive(payload: dict, context: dict | None = None) -> dict:
    context = context or {}
    next_state = cast(str | None, ACTION_RULE.get("transitions_to"))
    updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
    return {
        "doc_id": DOC_ID,
        "action_id": ACTION_ID,
        "payload": payload,
        "context": context,
        "allowed_in_states": ACTION_RULE.get("allowed_in_states", []),
        "next_state": next_state,
        "updates": updates,
        "workflow_objective": WORKFLOW_HINTS.get("business_objective"),
    }
