"""Bulk-check domain availability (RDAP, the official successor of WHOIS), plus DNS, email setup, SSL and redirects.

Actor: https://apify.com/piquant_astrolabe/domain-checker
Price: $0.0004 per domain with availabilityOnly=True, $0.001 per domain with all checks.
Invalid inputs are not charged.
"""

from _common import run_actor

candidates = ["apify.com", "example.com", "this-domain-is-probably-free-2027.com"]

rows = run_actor(
    "piquant_astrolabe/domain-checker",
    {"domains": candidates, "availabilityOnly": False},
    max_charge_usd="0.05",
)

for row in rows:
    ssl = row.get("ssl") or {}
    print(
        f"{row.get('domain'):45} {row.get('availability'):12} "
        f"registrar={row.get('registrar')} expires_in={row.get('daysUntilExpiry')}d "
        f"email={row.get('emailProvider')} ssl_days={ssl.get('daysUntilExpiry')}"
    )
