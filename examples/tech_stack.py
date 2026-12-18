"""Detect what websites are built with: CMS, ecommerce, analytics, ad pixels, frameworks, CDN, hosting, email provider.

Actor: https://apify.com/piquant_astrolabe/website-technology-detector
Price: $0.001 per website analysed.
"""

from _common import run_actor

rows = run_actor(
    "piquant_astrolabe/website-technology-detector",
    {"urls": ["apify.com", "vercel.com", "www.allbirds.com"], "includeEvidence": False},
    max_charge_usd="0.05",
)

for row in rows:
    print(
        f"{row.get('domain')}: cms={row.get('cms')} ecommerce={row.get('ecommerce')} "
        f"analytics={row.get('analytics')} hosting={row.get('hosting')} cdn={row.get('cdn')} "
        f"email={row.get('emailProvider')}"
    )
