import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

load_dotenv()


def digest(path: str, pages: int | None = None) -> str:
    reader = PdfReader(path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages[:pages])
    if not text.strip():
        raise SystemExit(f"{path}: no text layer (scanned PDF?), run it through OCR first")
    client = OpenAI(base_url=os.environ["LITELLM_API_BASE"], api_key=os.environ["LITELLM_API_KEY"])
    resp = client.chat.completions.create(
        model=os.environ.get("DIGEST_MODEL", "summary-small"),
        messages=[{"role": "user", "content": f"Write a one-page digest in Markdown:\n\n{text[:60000]}"}],
    )
    return resp.choices[0].message.content


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="One-page digest of a PDF")
    ap.add_argument("pdf")
    ap.add_argument("--pages", type=int, help="only read the first N pages")
    args = ap.parse_args()
    print(digest(args.pdf, args.pages))
