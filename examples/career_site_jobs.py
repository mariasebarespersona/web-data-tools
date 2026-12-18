"""Pull open jobs straight from company career sites (Greenhouse, Lever, Ashby, Workable, Recruitee...).

Actor: https://apify.com/piquant_astrolabe/career-site-jobs
Price: $0.002 per job; $0.01 per company hiring summary (mode "summary" or "both").
"""

from _common import run_actor

rows = run_actor(
    "piquant_astrolabe/career-site-jobs",
    {
        # A company domain or a career-site URL; the Actor finds the ATS board.
        "companies": ["airbnb.com", "notion.so", "https://jobs.lever.co/jobandtalent"],
        "mode": "both",             # "jobs", "summary" or "both"
        "keywords": ["engineer"],   # optional filter on job titles
        "postedWithinDays": 30,     # optional
    },
    max_charge_usd="0.20",
)

for row in rows:
    if row.get("type") == "companySummary":
        print(f"[{row.get('companyName')}] open jobs: {row.get('openJobs')}, new in 30 days: {row.get('newLast30Days')}")
    else:
        print(f"{row.get('companyName')}: {row.get('title')} | {row.get('location')} | {row.get('url')}")
