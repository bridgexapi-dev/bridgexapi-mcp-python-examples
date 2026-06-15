from __future__ import annotations

import asyncio
import json
import os

from client import call_tool


SEPARATOR = "─" * 46


async def main() -> None:
    result = await call_tool(
        "plan_message_execution",
        {
            "numbers": [
                os.getenv("BRIDGEXAPI_TEST_NUMBER", "31600000000")
            ],
            "message": "BridgeXAPI MCP planning test",
            "caller_id": os.getenv("BRIDGEXAPI_CALLER_ID", "BridgeXAPI"),
            "objective": "lowest_cost",
            "execution_scope": "public",
        },
    )

    payload = json.loads(result.content[0].text)

    print()
    print("BridgeXAPI MCP")
    print("AI-Native Messaging Execution Interface")
    print()
    print("PLAN → plan_message_execution()")
    print(SEPARATOR)
    print()

    print(f"Objective:          {payload['objective']}")
    print(f"Execution Scope:    {payload['execution_scope']}")
    print(f"Ready To Execute:   {payload['ready_to_execute']}")
    print(f"Message Length:     {payload['message_length']}")
    print()

    print("Eligible Routes")
    print("----------------")

    for route in payload["eligible_routes"]:
        print(f"✓ Route {route['route_id']} - {route['display_name']}")

    print()

    print("Estimated Routes")
    print("----------------")

    for route in payload["estimated_routes"]:
        print(
            f"Route {route['route_id']} | "
            f"Cost €{route['estimated_cost']} | "
            f"Balance OK: {route['sufficient_balance']}"
        )

    print()

    selected = payload["recommended_execution"]

    print("Recommended Execution")
    print("---------------------")
    print(f"Route:      {selected['route_id']}")
    print(f"Cost:       €{selected['estimated_cost']}")
    print(f"Currency:   {selected['currency']}")
    print()

    print("Next Tool")
    print("---------")
    print(payload["next_tool"])
    print()

    print("Execution Pipeline")
    print("------------------")

    pipeline = payload["execution_pipeline"]

    for i, tool in enumerate(pipeline):
        print(tool)
        if i != len(pipeline) - 1:
            print("↓")

    print()
    print(SEPARATOR)
    print("✓ Execution plan generated successfully.")
    print()


if __name__ == "__main__":
    asyncio.run(main())