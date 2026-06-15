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


def get_order_id() -> int:
    order_id = os.getenv("BRIDGEXAPI_ORDER_ID")

    if not order_id:
        raise RuntimeError(
            "BRIDGEXAPI_ORDER_ID is not configured. "
            "Add the order_id from send_sms to your .env file."
        )

    return int(order_id)


async def main() -> None:
    order_id = get_order_id()

    result = await call_tool(
        "get_order_summary",
        {
            "order_id": order_id,
        },
    )

    payload = extract_text_payload(result)
    order = payload.get("order", payload)

    total = int(order.get("total") or 0)
    delivered = int(order.get("delivered") or 0)
    failed = int(order.get("failed") or 0)
    pending = int(order.get("pending") or 0)

    execution_complete = total > 0 and pending == 0

    print()
    print("BridgeXAPI MCP")
    print("AI-Native Messaging Execution Interface")
    print()
    print("OBSERVE → get_order_summary()")
    print(SEPARATOR)
    print()

    print("Order ID")
    print("--------")
    print(order.get("order_id"))
    print()

    print("Order Status")
    print("------------")
    print(str(order.get("status") or "unknown").upper())
    print()

    print("Route")
    print("-----")
    print(order.get("route_id"))
    print()

    print("Messages")
    print("--------")
    print(f"Total:     {total}")
    print(f"Delivered: {delivered}")
    print(f"Failed:    {failed}")
    print(f"Pending:   {pending}")
    print()

    print("Progress")
    print("--------")
    print(f"{order.get('progress_pct', 0.0)}%")
    print()

    print("Execution Complete")
    print("------------------")
    print(execution_complete)
    print()

    print("Created At")
    print("----------")
    print(order.get("created_at"))
    print()

    print("Last DLR Update")
    print("---------------")
    print(order.get("last_dlr_update"))
    print()

    print(SEPARATOR)
    print("✓ Order summary reconstructed successfully.")
    print()


if __name__ == "__main__":
    asyncio.run(main())