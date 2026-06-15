from __future__ import annotations

import asyncio
import json
import os
from typing import Any

from client import call_tool


SEPARATOR = "─" * 50


def execution_enabled() -> bool:
    return os.getenv("BRIDGEXAPI_EXECUTE_SEND", "false").lower() == "true"


def extract_text_payload(result: Any) -> dict[str, Any]:
    if not getattr(result, "content", None):
        raise RuntimeError(
            "MCP response did not contain any content."
        )

    return json.loads(result.content[0].text)


def print_header() -> None:
    print()
    print("BridgeXAPI MCP")
    print("AI-Native Messaging Execution Interface")
    print()
    print("EXECUTE → send_sms()")
    print(SEPARATOR)
    print()


def print_safe_mode() -> None:
    print("Execution Status")
    print("----------------")
    print("SAFE MODE")
    print()

    print("Execution Policy")
    print("----------------")
    print("BRIDGEXAPI_EXECUTE_SEND=false")
    print()

    print("Message Dispatch")
    print("----------------")
    print("No SMS message was dispatched.")
    print()

    print("To Enable Execution")
    print("-------------------")
    print("Set BRIDGEXAPI_EXECUTE_SEND=true in .env")
    print()

    print(SEPARATOR)
    print("✓ Safe execution mode active.")
    print()


def print_execution_summary(payload: dict[str, Any]) -> None:
    messages = payload.get("messages") or []
    bx_message_ids = [
        message.get("bx_message_id")
        for message in messages
        if message.get("bx_message_id")
    ]

    print("Execution Status")
    print("----------------")
    print(str(payload.get("execution_status") or payload.get("status") or "unknown").upper())
    print()

    print("Execution Scope")
    print("---------------")
    print("public")
    print()

    print("Recipients")
    print("----------")
    print(payload.get("count") or len(messages) or 0)
    print()

    print("Order ID")
    print("--------")
    print(payload.get("order_id"))
    print()

    print("Route")
    print("-----")
    print(payload.get("route_id"))
    print()

    print("Balance After")
    print("-------------")
    balance_after = payload.get("balance_after")
    print(f"€{balance_after}" if balance_after is not None else "unknown")
    print()

    print("Message IDs")
    print("-----------")
    if bx_message_ids:
        for bx_message_id in bx_message_ids:
            print(f"• {bx_message_id}")
    else:
        print(f"{payload.get('count') or len(messages) or 0} accepted message(s)")
    print()

    print("Next Tool")
    print("---------")
    print(payload.get("next_recommended_tool") or "get_delivery_report")
    print()

    print(SEPARATOR)
    print("✓ Message execution completed.")
    print()


async def main() -> None:
    print_header()

    if not execution_enabled():
        print_safe_mode()
        return

    result = await call_tool(
        "send_sms",
        {
            "numbers": [
                os.getenv("BRIDGEXAPI_TEST_NUMBER", "31600000000")
            ],
            "message": "BridgeXAPI MCP execution test",
            "route_id": 1,
            "caller_id": os.getenv("BRIDGEXAPI_CALLER_ID", "BridgeXAPI"),
        },
    )

    payload = extract_text_payload(result)
    print_execution_summary(payload)


if __name__ == "__main__":
    asyncio.run(main())