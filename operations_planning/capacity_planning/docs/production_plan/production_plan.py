"""Doc runtime hooks for production_plan."""

class DocRuntime:
    doc_key = "production_plan"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'review', 'approve', 'release', 'close', 'archive']
