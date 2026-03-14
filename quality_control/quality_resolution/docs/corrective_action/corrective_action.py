"""Doc runtime hooks for corrective_action."""

class DocRuntime:
    doc_key = "corrective_action"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'execute', 'verify', 'close', 'archive']
