# notekeep v1: notes live in ~/.notekeep and never leave this machine.
def save_note(path, text):
    with open(path, "w") as f:
        f.write(text)

def stats():
    # Counts are computed locally and printed to the terminal only.
    return {"notes": count_local_notes()}
