"""Async PeopleSearch.im tool functions for AutoGen / AG2 agents."""

from __future__ import annotations

import asyncio
import json
import os
import urllib.request
from typing import Any, Dict, List, Optional

BASE_URL = "https://peoplesearch.im"


def _sync_request(method: str, path: str, body: Optional[Dict[str, Any]] = None, api_key: Optional[str] = None) -> Dict[str, Any]:
    key = (api_key if api_key is not None else os.environ.get("PEOPLESEARCH_API_KEY", "")).strip()
    headers = {"Accept": "application/json", "User-Agent": "autogen-peoplesearch-cookbook/1.0"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(f"{BASE_URL}{path}", data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


async def search_people(query: str, limit: int = 5) -> Dict[str, Any]:
    """Free plain-English B2B people search returning total count and masked previews."""
    return await asyncio.to_thread(_sync_request, "POST", "/api/v1/search", {"entity": "people", "query": query, "limit": limit})


async def deliver_people(query: str, count: int = 5, with_email: bool = True) -> Dict[str, Any]:
    """Unlock full B2B profiles and live SMTP-verified work emails (1 cr/profile + 1 cr/email found)."""
    return await asyncio.to_thread(_sync_request, "POST", "/api/v1/deliver", {"query": query, "count": count, "withEmail": with_email})


async def find_work_email(firstname: str, lastname: str, company_or_domain: str) -> Dict[str, Any]:
    """Find and live-verify a professional work email from name and company/domain."""
    return await asyncio.to_thread(
        _sync_request,
        "POST",
        "/api/v1/tools",
        {"tool": "work-email-finder", "input": {"firstname": firstname, "lastname": lastname, "companyOrDomain": company_or_domain}},
    )


async def verify_email(email: str) -> Dict[str, Any]:
    """Check live SMTP deliverability (deliverable, undeliverable, risky, unknown) without sending email."""
    return await asyncio.to_thread(_sync_request, "POST", "/api/v1/tools", {"tool": "email-verifier", "input": {"email": email}})


async def reverse_email_lookup(email: str) -> Dict[str, Any]:
    """Enrich an email address into full B2B profile, role, company, and LinkedIn URL."""
    return await asyncio.to_thread(_sync_request, "POST", "/api/v1/tools", {"tool": "reverse-email-lookup", "input": {"email": email}})


async def check_credits() -> Dict[str, Any]:
    """Return current PeopleSearch.im credit balance for the active API key."""
    return await asyncio.to_thread(_sync_request, "GET", "/api/v1/credits", None)


async def verify_email_batch(emails: List[str], concurrency: int = 5) -> List[Dict[str, Any]]:
    """Verify a list of email addresses concurrently with bounded concurrency."""
    sem = asyncio.Semaphore(max(1, concurrency))

    async def _one(addr: str) -> Dict[str, Any]:
        async with sem:
            res = await verify_email(addr)
            return {"email": addr, "result": res.get("result", res)}

    return await asyncio.gather(*[_one(e) for e in emails])
