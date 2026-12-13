"""AutoGen inbound signup enrichment & qualification helper."""

from __future__ import annotations

import asyncio
from typing import Any, Dict

from cookbooks.async_peoplesearch_tools import reverse_email_lookup, verify_email


async def qualify_inbound_lead(email: str) -> Dict[str, Any]:
    verif, person = await asyncio.gather(verify_email(email), reverse_email_lookup(email))
    profile = (person.get("result") or {}).get("profile") or {}
    title = str(profile.get("title") or "").lower()
    is_decision_maker = any(k in title for k in ("ceo", "cto", "founder", "vp", "head of", "director", "chief"))
    return {
        "email": email,
        "verdict": (verif.get("result") or {}).get("verdict", "unknown"),
        "found_profile": bool(profile),
        "name": profile.get("name"),
        "title": profile.get("title"),
        "company": profile.get("company"),
        "linkedin_url": profile.get("linkedinUrl"),
        "tier": "high_priority" if is_decision_maker else "standard",
    }
