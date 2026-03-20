"""Action handler seed for corrective_action:archive."""

from __future__ import annotations

from typing import Any, cast


DOC_ID = "corrective_action"
ACTION_ID = "archive"
ACTION_RULE: dict[str, Any] = {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'business_objective': 'inspect inputs and outputs, capture quality results, contain nonconformance, and verify corrective action', 'actors': ['inspector', 'quality lead', 'process owner', 'corrective-action owner'], 'start_condition': 'material, process output, or service output requires inspection', 'ordered_steps': ['Execute corrective action where needed.'], 'primary_actions': ['create', 'assign', 'execute', 'verify', 'close'], 'primary_transitions': ['corrective_action: opened -> assigned -> in_progress -> verified -> closed'], 'downstream_effects': ['feeds process improvement, supplier review, service recovery, and audit evidence'], 'action_actors': {'create': ['inspector'], 'assign': ['inspector'], 'execute': ['corrective-action owner'], 'verify': ['quality lead'], 'close': ['process owner'], 'archive': ['process owner']}}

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
