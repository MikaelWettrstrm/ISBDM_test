from pathlib import Path

ROOT = Path(
    r"Z:\Mina dokument\markdown-workspace\git_clone\ISBDM_test\docs\statements"
)

elements = [
    ("P1025", "has manifestation statement"),
    ("P1028", "has manifestation statement of title and responsibility"),
    ("P1029", "has manifestation statement of edition"),
    ("P1030", "has manifestation statement of publication, production, manufacture, or distribution"),
    ("P1031", "has manifestation statement of issue or iteration"),
    ("P1032", "has manifestation statement of category"),
    ("P1034", "has manifestation statement of identifier and terms of availability"),
    ("P1280", "has manifestation statement of extent")
]

ROOT.mkdir(parents=True, exist_ok=True)

for pid, label in elements:

    folder_name = f"{pid} {label}"
    folder = ROOT / folder_name

    folder.mkdir(parents=True, exist_ok=True)

    md_file = folder / f"{pid}.md"

    if not md_file.exists():
        md_file.write_text(
            f"# {label}\n",
            encoding="utf-8"
        )

    print(f"Created: {folder_name}")

print("Done")