"""Doc runtime hooks for improvement_idea."""

class DocRuntime:
    doc_key = "improvement_idea"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'approve', 'reject', 'close', 'archive']
