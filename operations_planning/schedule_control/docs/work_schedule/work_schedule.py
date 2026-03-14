"""Doc runtime hooks for work_schedule."""

class DocRuntime:
    doc_key = "work_schedule"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'publish', 'start', 'complete', 'close', 'archive']
