"""AutoGen v0.4+ AssistantAgent wired to PeopleSearch.im async tools."""

from __future__ import annotations

import asyncio
import os

from cookbooks.async_peoplesearch_tools import (
    check_credits,
    deliver_people,
    find_work_email,
    search_people,
    verify_email,
)


async def main() -> None:
    from autogen_agentchat.agents import AssistantAgent
    from autogen_ext.models.openai import OpenAIChatCompletionClient

    model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", api_key=os.environ["OPENAI_API_KEY"])
    agent = AssistantAgent(
        name="b2b_prospecting_agent",
        model_client=model_client,
        tools=[search_people, check_credits, deliver_people, find_work_email, verify_email],
        system_message=(
            "You are a B2B lead research agent. Always call search_people first (free) to validate the audience, "
            "check_credits before spending, and deliver_people with with_email=True to return verified decision-maker emails."
        ),
    )
    result = await agent.run(task="Find 3 Heads of Engineering at Series B SaaS companies in Austin with verified work emails.")
    print(result.messages[-1].content)


if __name__ == "__main__":
    asyncio.run(main())
