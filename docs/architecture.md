# architecture.md

# BridgeXAPI MCP Architecture

BridgeXAPI MCP is an AI-native messaging execution interface built on top of the BridgeXAPI messaging infrastructure.

The MCP server does not replace the existing API or SDK ecosystem.

Instead, it exposes the same execution primitives through an interface designed for autonomous reasoning systems.

```
                BridgeXAPI

        Messaging Execution Layer

                  │

      ┌───────────┴───────────┐

      │                       │

 Python SDK              MCP Server

 Developers               AI Agents

      │                       │

      └───────────┬───────────┘

                  │

      Same Execution Primitives
```

Both interfaces ultimately invoke the same routing engine, pricing engine, execution pipeline and delivery observation infrastructure.

The execution engine remains identical.

Only the interface changes.

## Human Interface

Human developers typically consume:

* REST APIs
* SDKs
* Dashboard
* Documentation

Humans already understand execution semantics before integration.

## Agent Interface

AI agents consume:

* MCP tools
* Capability discovery
* Execution planning
* Validation
* Execution
* Observation

Agents reconstruct execution behavior dynamically instead of relying on static documentation.

BridgeXAPI therefore exposes messaging capabilities instead of isolated endpoints.

The platform becomes self-describing.

The execution layer remains the center of the architecture.
