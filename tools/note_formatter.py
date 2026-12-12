"""Starter example showing the Campus Command-Line Toolkit contract."""

AUTHOR = "Mack Klupp"
APP_NAME = "Note Formatter"


def run():
    print("\nNote Formatter")
    print("Enter your note one line at a time.")
    print("The first line will be the title.")
    print("Press Enter on an empty line to finish.\n")

    lines = []

    while True:
        line = input().strip()

        if line == "":
            break

        lines.append(line)

    if not lines:
        print("No note was entered.")
        return

    print("\nFormatted Note:")
    print("# " + lines[0])

    for line in lines[1:]:
        print("- " + line)

    print("\nNote formatting complete.")
