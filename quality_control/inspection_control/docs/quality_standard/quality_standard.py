"""Doc runtime hooks for quality_standard."""

class DocRuntime:
    doc_key = "quality_standard"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'approve', 'archive']
