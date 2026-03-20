"""Action handler seed for work_schedule:publish."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "work_schedule"
ACTION_ID = "publish"
ACTION_RULE: dict[str, Any] = {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': 'published'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'translate demand and forecast inputs into executable operational plans and schedules', 'actors': ['planner', 'operations lead', 'scheduler'], 'start_condition': 'forecast or demand inputs require operational planning', 'ordered_steps': ['Publish the executable work schedule.'], 'primary_actions': ['create', 'approve', 'publish'], 'primary_transitions': ['work_schedule: draft -> approved -> active'], 'downstream_effects': ['feeds process execution, service scheduling, and procurement planning'], 'action_actors': {'create': ['planner'], 'publish': ['planner'], 'close': ['planner'], 'archive': ['planner']}}

def handle_publish(payload: dict, context: dict | None = None) -> dict:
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
