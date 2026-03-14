"""Doc runtime hooks for process_definition."""

class DocRuntime:
    doc_key = "process_definition"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'update', 'review', 'approve', 'publish', 'archive']
