"""Doc runtime hooks for kaizen_event."""

class DocRuntime:
    doc_key = "kaizen_event"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'schedule', 'run', 'complete', 'archive']
