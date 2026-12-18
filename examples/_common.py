"""Small helper shared by the examples: run one Apify Actor and return its rows."""

import os
import sys
from decimal import Decimal

from apify_client import ApifyClient


def run_actor(actor_id: str, run_input: dict, max_charge_usd: str = "0.50") -> list[dict]:
    """Run a pay-per-event Actor and return the items of its default dataset.

    max_charge_usd caps what the run can charge you. The Actor stops when it reaches it.
    """
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set the APIFY_TOKEN environment variable (Apify Console > Settings > API & Integrations).")

    client = ApifyClient(token)
    run = client.actor(actor_id).call(
        run_input=run_input,
        max_total_charge_usd=Decimal(max_charge_usd),
    )
    if run is None or run.default_dataset_id is None:
        sys.exit("The run did not start or produced no dataset.")
    if run.status != "SUCCEEDED":
        print(f"Run finished with status {run.status}. Details: {run.console_url}", file=sys.stderr)
    return list(client.dataset(run.default_dataset_id).iterate_items())
