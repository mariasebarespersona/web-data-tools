"""Get title, description, Open Graph tags, logo, favicon and social profiles of websites.

Actor: https://apify.com/piquant_astrolabe/website-metadata-logo
Price: $0.001 per website read. Sites that cannot be read are not charged.
"""

from _common import run_actor

rows = run_actor(
    "piquant_astrolabe/website-metadata-logo",
    {"urls": ["apify.com", "https://github.com", "https://www.python.org"]},
    max_charge_usd="0.05",
)

for row in rows:
    print(f"{row.get('domain')}: {row.get('title')!r}")
    print(f"  logo={row.get('logo')} favicon={row.get('favicon')}")
    print(f"  social={row.get('socialProfiles')}")
