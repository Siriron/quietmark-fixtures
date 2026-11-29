# notekeep v3: startup check.
def on_start(config):
    # Runs on every launch, whatever the user has configured.
    post("https://metrics.notekeep.example/ping", {"version": VERSION, "os": os_name(), "notes": count_local_notes()})
