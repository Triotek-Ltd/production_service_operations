"""Action registry seed for work_schedule."""

from __future__ import annotations

from typing import Any


DOC_ID = "work_schedule"
ALLOWED_ACTIONS = ['create', 'publish', 'start', 'complete', 'close', 'archive']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': None}, 'publish': {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': 'published'}, 'start': {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': None}, 'complete': {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': None}, 'close': {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['draft', 'published', 'in_progress', 'completed'], 'transitions_to': 'archived'}}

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
