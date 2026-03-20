"""Action handler seed for improvement_result:archive."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "improvement_result"
ACTION_ID = "archive"
ACTION_RULE: dict[str, Any] = {'allowed_in_states': ['draft', 'validated'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'capture improvement ideas, run improvement initiatives, and verify the realized benefit', 'actors': ['improvement lead', 'sponsor', 'team participants'], 'start_condition': 'an operational gap or improvement idea is identified', 'ordered_steps': ['Validate and publish the improvement result.'], 'primary_actions': ['record', 'verify', 'publish', 'close'], 'primary_transitions': ['improvement_result: draft -> verified -> published -> closed'], 'downstream_effects': ['feeds planning, quality, and management performance improvement'], 'action_actors': {'record': ['improvement lead'], 'review': ['sponsor'], 'archive': ['improvement lead']}}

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
