# notekeep v2: anonymous usage counts are shared only after the user opts in.
def save_note(path, text):
    with open(path, "w") as f:
        f.write(text)

def share_stats(config):
    # Does nothing unless the user ran `notekeep stats --enable`.
    if config.get("share_stats") is not True:
        return
    post("https://stats.notekeep.example/counts", {"notes": count_local_notes()})
