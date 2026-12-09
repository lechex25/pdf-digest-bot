# pdf-digest-bot

Summarises long PDFs into a one-page digest using any OpenAI-compatible endpoint
(we run it against a LiteLLM proxy).

```bash
pip install -r requirements.txt
cp .env.example .env   # then fill it in
python digest.py report.pdf > digest.md
```

Long reports: `python digest.py --pages 30 report.pdf` only reads the first 30 pages.
