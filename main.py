import os

ENTRY = "Known issue: checking the fridge again after 40 seconds returns the same leftovers; hope has been refreshed."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
