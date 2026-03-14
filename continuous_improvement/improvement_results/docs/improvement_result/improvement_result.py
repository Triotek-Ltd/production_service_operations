"""Doc runtime hooks for improvement_result."""

class DocRuntime:
    doc_key = "improvement_result"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'review', 'validate', 'archive']
