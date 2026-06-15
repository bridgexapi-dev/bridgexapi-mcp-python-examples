from __future__ import annotations

from typing import Any

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

from config import get_api_key, get_mcp_url


async def call_tool(
    tool_name: str,
    arguments: dict[str, Any] | None = None,
) -> Any:
    async with streamablehttp_client(
        get_mcp_url(),
        headers={
            "X-API-Key": get_api_key(),
        },
    ) as (read_stream, write_stream, _):
        async with ClientSession(
            read_stream,
            write_stream,
        ) as session:
            await session.initialize()

            return await session.call_tool(
                tool_name,
                arguments or {},
            )