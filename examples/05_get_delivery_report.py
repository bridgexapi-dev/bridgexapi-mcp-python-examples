from __future__ import annotations

import asyncio
import json
import os
from typing import Any

from client import call_tool


SEPARATOR = "─" * 50


def extract_text_payload(result: Any) -> dict[str, Any]:
    if not getattr(result, "content", None):
        raise RuntimeError(
            "MCP response did not contain any content."
        )

    return json.loads(result.content[0].text)


def get_bx_message_id() -> str:
    bx_message_id = os.getenv("BRIDGEXAPI_BX_MESSAGE_ID")

    if not bx_message_id:
        raise RuntimeError(
            "BRIDGEXAPI_BX_MESSAGE_ID is not configured. "
            "Add the bx_message_id from send_sms to your .env file."
        )

    return bx_message_id


async def main() -> None:
    bx_message_id = get_bx_message_id()

    result = await call_tool(
        "get_delivery_report",
        {
            "bx_message_id": bx_message_id,
        },
    )

    payload = extract_text_payload(result)

    print()
    print("BridgeXAPI MCP")
    print("AI-Native Messaging Execution Interface")
    print()
    print("OBSERVE → get_delivery_report()")
    print(SEPARATOR)
    print()

    print("BX Message ID")
    print("-------------")
    print(payload.get("bx_message_id"))
    print()

    print("Delivery State")
    print("--------------")
    print(payload.get("delivery_state") or payload.get("status"))
    print()

    print("Execution Complete")
    print("------------------")
    print(payload.get("execution_complete"))
    print()

    print("Route")
    print("-----")
    print(payload.get("route_id"))
    print()

    print("Order ID")
    print("--------")
    print(payload.get("sms_order_id"))
    print()

    print("MSISDN")
    print("------")
    print(payload.get("msisdn"))
    print()

    print("Error")
    print("-----")
    print(payload.get("error"))
    print()

    print("Next Tool")
    print("---------")
    print(payload.get("next_recommended_tool"))
    print()

    print(SEPARATOR)
    print("✓ Delivery state observed successfully.")
    print()


if __name__ == "__main__":
    asyncio.run(main())