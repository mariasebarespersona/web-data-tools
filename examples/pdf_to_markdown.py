"""Convert PDF, DOCX, PPTX or XLSX links to clean Markdown for RAG / LLM pipelines.

Actor: https://apify.com/piquant_astrolabe/document-to-markdown
Price: $0.002 per converted document, plus $0.004 per page that needs OCR.
"""

from _common import run_actor

rows = run_actor(
    "piquant_astrolabe/document-to-markdown",
    {
        "documentUrls": ["https://arxiv.org/pdf/1706.03762"],
        "ocrMode": "auto",      # OCR only pages without a text layer
        "chunkSize": 1500,      # 0 = one row per document; >0 = also split into chunks
        "chunkOverlap": 200,
    },
    max_charge_usd="0.10",
)

for row in rows:
    if row.get("error"):
        print(f"{row.get('url')}: {row['error']}")
        continue
    print(f"{row.get('title')!r}: {row.get('pageCount')} pages, ~{row.get('approxTokens')} tokens, {row.get('ocrPages')} OCR pages")
    print(str(row.get("content", ""))[:500], "...")
