# Web data tools for AI agents and scripts

Five small, pay-per-use tools that run on [Apify](https://apify.com). Each one does a single job and returns clean JSON. You can call them from Python, from any HTTP client, or from an AI agent through MCP.

| Tool | What it returns | Price |
|---|---|---|
| [Document to Markdown](https://apify.com/piquant_astrolabe/document-to-markdown) | PDF, DOCX, PPTX or XLSX links converted to Markdown, with OCR for scanned pages and optional chunks for RAG | $0.002 per document, plus $0.004 per OCR page |
| [Domain Checker](https://apify.com/piquant_astrolabe/domain-checker) | Domain availability through RDAP (the official successor of WHOIS), registrar, expiry, DNS, email setup, SSL and redirects | $0.001 per domain ($0.0004 for availability only) |
| [Career Site Jobs](https://apify.com/piquant_astrolabe/career-site-jobs) | Open jobs taken straight from company career sites (Greenhouse, Lever, Ashby, Workable, Recruitee and more), plus hiring summaries | $0.002 per job, $0.01 per company summary |
| [Website Metadata, Logo & Favicon](https://apify.com/piquant_astrolabe/website-metadata-logo) | Title, description, Open Graph tags, logo, favicon, preview image and social profiles | $0.001 per website |
| [Website Technology Detector](https://apify.com/piquant_astrolabe/website-technology-detector) | CMS, ecommerce platform, analytics, ad pixels, frameworks, CDN, hosting and email provider, with evidence | $0.001 per website |

Inputs that fail (invalid domains, sites that cannot be read) are not charged. Every run accepts a spending cap, so a run never costs more than you allow. Apify's free plan includes monthly usage credit, which is enough to try all five.

## Quick start (Python)

```bash
pip install -r examples/requirements.txt
export APIFY_TOKEN=...   # Apify Console > Settings > API & Integrations
python examples/domain_check.py
```

Each script in [`examples/`](examples) runs one tool and prints its results:

- [`pdf_to_markdown.py`](examples/pdf_to_markdown.py): converts a paper to Markdown and splits it into chunks.
- [`domain_check.py`](examples/domain_check.py): checks a list of name ideas.
- [`career_site_jobs.py`](examples/career_site_jobs.py): lists engineering jobs and hiring summaries for three companies.
- [`website_metadata.py`](examples/website_metadata.py): gets logos, favicons and social links.
- [`tech_stack.py`](examples/tech_stack.py): finds the tech stack of three sites.

All of them use the same pattern:

```python
from decimal import Decimal
from apify_client import ApifyClient

client = ApifyClient("<APIFY_TOKEN>")
run = client.actor("piquant_astrolabe/domain-checker").call(
    run_input={"domains": ["example.com", "my-next-startup-name.com"]},
    max_total_charge_usd=Decimal("0.05"),  # spending cap for this run
)
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(row["domain"], row["availability"])
```

## Without Python (HTTP)

```bash
curl -X POST "https://api.apify.com/v2/acts/piquant_astrolabe~website-metadata-logo/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["apify.com", "python.org"]}'
```

## From an AI agent (MCP)

Apify's hosted MCP server can expose just these five tools. Add this to an MCP client that supports remote servers, such as Claude, Cursor or VS Code:

```json
{
  "mcpServers": {
    "web-data-tools": {
      "url": "https://mcp.apify.com?tools=piquant_astrolabe/document-to-markdown,piquant_astrolabe/domain-checker,piquant_astrolabe/career-site-jobs,piquant_astrolabe/website-metadata-logo,piquant_astrolabe/website-technology-detector"
    }
  }
}
```

On first use, the client opens a browser window so you can sign in to Apify. If your client does not support that, add the header `"Authorization": "Bearer <APIFY_TOKEN>"`. See [Apify's MCP docs](https://docs.apify.com/platform/integrations/mcp).

The same server is listed in the [MCP Registry](https://registry.modelcontextprotocol.io) as `io.github.mariasebarespersona/web-data-tools` ([`server.json`](server.json)).

## How these tools are made

The tools, this README and the examples were built with the help of an AI coding agent (Claude). Each tool is tested on real inputs before every release, and its source runs on Apify's platform. Questions, bugs or missing features: open an [issue](../../issues).

## License

The example code in this repository is MIT licensed. The tools themselves are hosted services on Apify and are billed through your Apify account.
