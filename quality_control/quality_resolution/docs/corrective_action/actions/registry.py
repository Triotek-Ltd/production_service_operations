"""Action registry seed for corrective_action."""

from __future__ import annotations

from typing import Any


DOC_ID = "corrective_action"
ALLOWED_ACTIONS = ['create', 'assign', 'execute', 'verify', 'close', 'archive']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': None}, 'assign': {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': 'in_progress'}, 'execute': {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': None}, 'verify': {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': None}, 'close': {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['open', 'assigned', 'in_progress', 'verified'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'

def get_action_handler_name(action_id: str) -> str:
    return f"handle_{action_id}"

def get_action_module_path(action_id: str) -> str:
    return f"actions/{action_id}.py"

def action_contract(action_id: str) -> dict:
    return {
        "state_field": STATE_FIELD,
        "rule": ACTION_RULES.get(action_id, {}),
    }
