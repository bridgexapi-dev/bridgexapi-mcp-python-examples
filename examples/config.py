from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_PATH = PROJECT_ROOT / ".env"

load_dotenv(ENV_PATH)


def get_mcp_url() -> str:
    return os.getenv(
        "BRIDGEXAPI_MCP_URL",
        "https://agent.bridgexapi.io/mcp",
    )


def get_api_key() -> str:
    api_key = os.getenv("BRIDGEXAPI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "BRIDGEXAPI_API_KEY is not configured. "
            "Copy .env.example to .env and add your BridgeXAPI API key."
        )

    return api_key