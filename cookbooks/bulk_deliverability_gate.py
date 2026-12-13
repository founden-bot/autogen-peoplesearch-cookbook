"""Bulk async email deliverability gate using PeopleSearch.im."""

from __future__ import annotations

import asyncio
import json
import sys
from cookbooks.async_peoplesearch_tools import verify_email_batch


async def main() -> None:
    emails = [a.strip() for a in sys.argv[1:] if "@" in a]
    if not emails:
        print("Usage: python cookbooks/bulk_deliverability_gate.py a@company.com b@company.com")
        return
    results = await verify_email_batch(emails, concurrency=5)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
