from pathlib import Path
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

URL = "https://www.sec.gov/Archives/edgar/data/1832483/000183248326000019/serv-20260331.htm"

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data/raw/serve_robotics/serve_2026_q1_10q.html"
MD_PATH = BASE_DIR / "data/markdown/serve_robotics/serve_2026_q1_10q.md"

HEADERS = {
    "User-Agent": "your_email@example.com"
}

def clean_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    return str(soup)

def main():
    response = requests.get(URL, headers=HEADERS, timeout=30)
    response.raise_for_status()

    html = response.text
    RAW_PATH.write_text(html, encoding="utf-8")

    cleaned = clean_html(html)
    markdown = md(cleaned, heading_style="ATX")

    front_matter = """---
company: "Serve Robotics"
ticker: "SERV"
source_type: "10-Q"
period: "Q1 2026"
filing_date: "2026-05-07"
document_date: "2026-03-31"
url: "https://ir.serverobotics.com/node/9636/html"
---

"""

    MD_PATH.write_text(front_matter + markdown, encoding="utf-8")
    print(f"Saved markdown to: {MD_PATH}")

if __name__ == "__main__":
    main()
