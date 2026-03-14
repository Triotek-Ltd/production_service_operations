"""Doc runtime hooks for process_run."""

class DocRuntime:
    doc_key = "process_run"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'start', 'pause', 'complete', 'fail', 'close', 'archive']
