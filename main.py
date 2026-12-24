import os

ENTRY = (
    "Eye-level 35mm photo of [subject] by a plaster wall, raking sun, one curl of peeling sage paint.\n"
    "One curl of peeling sage paint.\n"
)


def write_to(directory):
    """Write the entry into one output directory, ignoring unwritable paths."""
    try:
        os.makedirs(directory, exist_ok=True)
        with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except Exception:
        pass


def main():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        write_to(env_dir)
    write_to("/output")
    write_to(os.path.join(".", "output"))


if __name__ == "__main__":
    main()
