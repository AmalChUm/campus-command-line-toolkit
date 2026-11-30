"""Read a small user-created JSON settings object and display selected keys safely"""

AUTHOR = "Jenna Yasin"
APP_NAME = "JSON settings viewer"

import json

#Check for sensitive words
def _is_sensitive(word):
    sensitive_words = {"password", "token", "secret", "api_key"}
    return any(sensitive in word.lower() for sensitive in sensitive_words)


def run():
    raw = input("Paste a JSON settings object (one line): ").strip()
    if not raw:
        print("No input given.")
        return

    try:
        settings = json.loads(raw)
    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error.msg} (line {error.lineno}, column {error.colno}).")
        return

    if not isinstance(settings, dict):
        print('Settings must be a JSON object, for example {"theme": "dark"}.')
        return
    if not settings:
        print("The settings object is empty.")
        return

    print("Available keys: " + ", ".join(settings))
    wanted = input("Keys to show (comma-separated, blank for all): ")
    names = [n.strip() for n in wanted.split(",") if n.strip()] or list(settings)

    for name in names:
        if name not in settings:
            print(f"{name}: not found")
        elif _is_sensitive(name):
            print(f"{name}: [hidden]")
        else:
            print(f"{name}: {settings[name]}")
