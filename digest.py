import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

load_dotenv()


def digest(path: str) -> str:
    text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    client = OpenAI(base_url=os.environ["LITELLM_API_BASE"], api_key=os.environ["LITELLM_API_KEY"])
    resp = client.chat.completions.create(
        model=os.environ.get("DIGEST_MODEL", "summary-small"),
        messages=[{"role": "user", "content": f"Write a one-page digest in Markdown:\n\n{text[:60000]}"}],
    )
    return resp.choices[0].message.content


if __name__ == "__main__":
    print(digest(sys.argv[1]))
