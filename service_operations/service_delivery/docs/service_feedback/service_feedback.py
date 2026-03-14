"""Doc runtime hooks for service_feedback."""

class DocRuntime:
    doc_key = "service_feedback"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['capture', 'review', 'escalate', 'close', 'archive']
