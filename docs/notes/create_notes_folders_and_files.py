from pathlib import Path

ROOT = Path(
    r"Z:\Mina dokument\markdown-workspace\git_clone\ISBDM_test\docs\notes"
)

elements = [
    ("P1200", "has note on manifestation statement"),
    ("P1201", "has note on manifestation statement of edition"),
    ("P1202", "has note on manifestation statement of identifier and terms of availability"),
    ("P1203", "has note on manifestation statement of publication, production, manufacture, or distribution"),
    ("P1204", "has note on manifestation statement of issue or iteration"),
    ("P1205", "has note on manifestation statement of category"),
    ("P1206", "has note on manifestation statement of title and responsibility"),
    ("P1207", "has note on manifestation"),

    ("P1219", "has note on category of manifestation"),

    ("P1265", "has note on entity associated with manifestation"),
    ("P1266", "has note on agent associated with manifestation"),
    ("P1267", "has note on expression associated with manifestation"),
    ("P1268", "has note on item associated with manifestation"),
    ("P1269", "has note on manifestation associated with manifestation"),

    ("P1270", "has note on work associated with manifestation"),
    ("P1271", "has note on place associated with manifestation"),
    ("P1272", "has note on time-span associated with manifestation"),
    ("P1273", "has note on nomen associated with manifestation"),

    ("P1282", "has note on manifestation statement of extent"),
    ("P1284", "has note on physical characteristic")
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