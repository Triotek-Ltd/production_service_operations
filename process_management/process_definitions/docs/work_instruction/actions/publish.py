"""Action handler seed for work_instruction:publish."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "work_instruction"
ACTION_ID = "publish"
ACTION_RULE: dict[str, Any] = {'allowed_in_states': ['draft', 'approved', 'published', 'superseded'], 'transitions_to': 'published'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'define repeatable operational processes, run them consistently, and remove execution bottlenecks', 'actors': ['process owner', 'operator', 'improvement lead'], 'start_condition': 'a managed operational process is defined or executed', 'ordered_steps': ['Publish or revise the process definition.', 'Resolve process issues and update instructions if needed.'], 'primary_actions': ['create', 'review', 'approve', 'publish', 'resolve', 'close', 'update'], 'primary_transitions': ['work_instruction: draft -> active'], 'downstream_effects': ['supports quality control, improvement, and operational consistency'], 'action_actors': {'create': ['process owner'], 'update': ['process owner'], 'review': ['operator'], 'publish': ['process owner'], 'archive': ['process owner']}}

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
