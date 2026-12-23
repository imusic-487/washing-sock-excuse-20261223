import os

LINE = (
    "I ate the grey left ankle sock because you wash one muddy sneaker "
    "on Delicate and call my new knocking 'probably fine' \u2014 call it rent."
)


def write_entry():
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join("output", "entry.txt"))

    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    write_entry()
