from pathlib import Path
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = Path(
    r"Z:\Mina dokument\markdown-workspace\git_clone\ISBDM_test\docs\attributes"
)

BASE_URL = "https://www.iflastandards.info/ISBDM/docs/attributes/"

print(f"Working in: {ROOT}")

if not ROOT.exists():
    raise FileNotFoundError(f"Folder not found: {ROOT}")

for folder in ROOT.iterdir():

    if not folder.is_dir():
        continue

    if not folder.name.startswith("P"):
        continue

    pid = folder.name.split()[0]      # P1022
    numeric_id = pid[1:]              # 1022

    url = f"{BASE_URL}{numeric_id}.html"

    print(f"Processing {pid}")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        content = soup.find(
            "div",
            class_=["col-md-7", "border", "rounded"]
        )

        if content is None:
            print(f"  WARNING: No content found for {pid}")
            continue

        markdown_text = markdownify(
            str(content),
            heading_style="ATX"
        )

        md_file = folder / f"{pid}.md"

        md_file.write_text(
            markdown_text,
            encoding="utf-8"
        )

        print(f"  Updated {md_file}")

    except Exception as e:
        print(f"  ERROR processing {pid}: {e}")

print("Done.")