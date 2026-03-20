"""Action handler seed for capacity_plan:approve."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "capacity_plan"
ACTION_ID = "approve"
ACTION_RULE: dict[str, Any] = {'allowed_in_states': ['draft', 'approved', 'active'], 'transitions_to': 'approved'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'translate demand and forecast inputs into executable operational plans and schedules', 'actors': ['planner', 'operations lead', 'scheduler'], 'start_condition': 'forecast or demand inputs require operational planning', 'ordered_steps': ['Validate capacity and constraints.'], 'primary_actions': ['create', 'review', 'adjust'], 'primary_transitions': ['capacity_plan: draft -> reviewed -> adjusted'], 'downstream_effects': ['feeds process execution, service scheduling, and procurement planning'], 'action_actors': {'create': ['planner'], 'review': ['operations lead'], 'approve': ['operations lead'], 'activate': ['planner'], 'archive': ['planner']}}

def handle_approve(payload: dict, context: dict | None = None) -> dict:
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
