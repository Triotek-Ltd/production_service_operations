"""Action registry seed for process_run."""

from __future__ import annotations

from typing import Any


DOC_ID = "process_run"
ALLOWED_ACTIONS = ['create', 'start', 'pause', 'complete', 'fail', 'close', 'archive']
ACTION_RULES: dict[str, dict[str, Any]] = {'create': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': None}, 'start': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': None}, 'pause': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': None}, 'complete': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': None}, 'fail': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': None}, 'close': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': 'closed'}, 'archive': {'allowed_in_states': ['planned', 'running', 'completed', 'failed'], 'transitions_to': 'archived'}}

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
