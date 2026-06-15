from __future__ import annotations

import asyncio
import json

from client import call_tool


async def main() -> None:
    result = await call_tool("list_execution_pipeline")

    if not result.content:
        print("No execution pipeline returned.")
        return

    payload = json.loads(result.content[0].text)

    print()
    print("BridgeXAPI MCP")
    print("AI-Native Messaging Execution Interface")
    print()
    print("PLAN → list_execution_pipeline()")
    print("────────────────────────────────────────────────")
    print()

    print(json.dumps(payload, indent=2))

    print()
    print("────────────────────────────────────────────────")
    print("Execution pipeline reconstructed successfully.")
    print()


if __name__ == "__main__":
    asyncio.run(main())