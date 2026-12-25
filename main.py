import os

# One reusable image prompt: swap [subject] for anything. The paint
# curl lifting off bare plaster is the one forced detail, named on line two.
ENTRY = (
    "Eye-level 35mm photo of [subject] by a wall, raking sun, "
    "one curl of peeling sage paint lifting off bare plaster.\n"
    "Peeling sage paint curl."
)


def write_entry():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError as exc:
            print(f"skip {path}: {exc}")
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    write_entry()
