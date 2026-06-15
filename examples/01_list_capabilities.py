from __future__ import annotations

import asyncio
import json
from typing import Any

from client import call_tool


SEPARATOR = "─" * 50


def extract_text_payload(result: Any) -> dict[str, Any]:
    """
    Extract the JSON payload returned by the MCP tool.
    """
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
    print("DISCOVER → list_capabilities()")
    print(SEPARATOR)
    print()


def print_footer() -> None:
    print()
    print(SEPARATOR)
    print("Capability discovery completed successfully.")


async def main() -> None:
    print_header()

    result = await call_tool(
        "list_capabilities",
    )

    payload = extract_text_payload(result)

    print(
        json.dumps(
            payload,
            indent=2,
            ensure_ascii=False,
        )
    )

    print_footer()


if __name__ == "__main__":
    asyncio.run(main())