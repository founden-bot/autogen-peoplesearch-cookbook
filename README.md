# Microsoft AutoGen / AG2 PeopleSearch.im Cookbook

Async tool-calling agent cookbooks for Microsoft AutoGen (`autogen-agentchat` v0.4+) and AG2 powered by PeopleSearch.im's REST API and remote Streamable-HTTP MCP server (`https://peoplesearch.im/api/mcp`).

## Included Async Cookbooks

1. `cookbooks/async_peoplesearch_tools.py`: Production `httpx.AsyncClient` tool functions (`search_people`, `deliver_people`, `find_work_email`, `verify_email`, `reverse_email_lookup`, `check_credits`) ready for AutoGen `FunctionTool` / `AssistantAgent`.
2. `cookbooks/lead_enrichment_agent.py`: Async AutoGen `AssistantAgent` that previews ICP counts for free, validates credit balance, and unlocks verified B2B decision-maker contacts.
3. `cookbooks/inbound_qualification_swarm.py`: Multi-agent AutoGen team that reverse-enriches inbound signup emails into full B2B profiles + LinkedIn URLs and scores enterprise fit.
4. `cookbooks/bulk_deliverability_gate.py`: Async concurrent email verification pipeline with semaphore throttling and bounce-risk filtering.

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
python -m unittest discover -s tests
python cookbooks/lead_enrichment_agent.py
```

## API Keys and Prepaid Stripe Credit Packs

1. Create a free account and generate an API key (`sk_sift_...`) at [peoplesearch.im/developers](https://peoplesearch.im/developers) (10 free credits included; preview search also works keyless).
2. Top up anytime with one-time prepaid Stripe credit packs at [peoplesearch.im/pricing](https://peoplesearch.im/pricing) (credits are valid for 12 months from purchase, zero seat fees, no required subscription):

| Pack | Price (One-Time) | Credits | Cost / Credit | Typical Output |
| :--- | :--- | :--- | :--- | :--- |
| Trial | $5 | 100 | $0.050 | ~50 full profiles with verified work emails |
| Starter | $19 | 500 | $0.038 | ~250 full profiles with verified work emails |
| Scale | $50 | 1,800 | $0.028 | ~900 full profiles with verified work emails |
| Agency | $150 | 5,600 | $0.027 | ~2,800 full profiles with verified work emails |

Optional monthly rollover plans ($19/mo for 600 credits, $49/mo for 1,800 credits, $149/mo for 6,000 credits) and pay-per-call HTTP 402 agent endpoints (x402 USDC on Base and Stripe MPP on Tempo USDC.e) are also available. Credits spent on work email lookups are automatically refunded if no verified address is found.

