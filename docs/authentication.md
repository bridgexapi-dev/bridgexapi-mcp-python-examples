# BridgeXAPI MCP Authentication

# Authentication Model

BridgeXAPI MCP separates capability discovery from execution.

The platform is designed so that autonomous systems can understand the execution model before authenticating.

Execution itself always requires an API key.

```
Capability Discovery

        │

        ▼

Understand Platform

        │

        ▼

Authenticate

        │

        ▼

Execute Messaging

        │

        ▼

Observe Delivery
```

This separation allows AI systems to reason about infrastructure before requesting execution privileges.

---

# API Key Authentication

BridgeXAPI MCP uses API key authentication.

Every executable MCP request should include:

```
X-API-Key: YOUR_API_KEY
```

The API key identifies the execution account and determines:

* execution permissions
* available routes
* balance availability
* execution scope
* pricing visibility
* delivery observability

Authentication occurs before execution begins.

---

# Agent Discovery

BridgeXAPI exposes public agent-readable interfaces that describe the platform.

```
https://agent.bridgexapi.io/

https://agent.bridgexapi.io/manifest
```

These endpoints describe:

* execution lifecycle
* platform capabilities
* authentication model
* recommended tools
* execution philosophy

They do not perform messaging execution.

---

# MCP Endpoint

The executable MCP endpoint is:

```
https://agent.bridgexapi.io/mcp
```

After authentication, AI agents may invoke messaging execution tools through the MCP protocol.

Example request header:

```
X-API-Key: bx_live_xxxxxxxxxxxxxxxxx
```

---

# Discovery Before Execution

BridgeXAPI encourages agents to discover infrastructure before attempting execution.

Typical execution flow:

```
list_capabilities()

↓

list_execution_pipeline()

↓

plan_message_execution()

↓

send_sms()

↓

get_delivery_report()
```

Execution should be the final stage of a reasoning process.

---

# Security Model

Discovery is informational.

Execution is authenticated.

Delivery observation is authenticated.

Execution planning may expose account-specific routing recommendations depending on available permissions.

This model allows infrastructure to remain self-describing while protecting execution resources.

---

# Authentication Philosophy

Traditional APIs authenticate before the platform becomes understandable.

BridgeXAPI MCP reverses that experience.

The platform first explains itself.

The autonomous system understands available capabilities.

Only then does execution authentication occur.

Humans read documentation.

AI agents discover infrastructure.

Authentication enables execution, not understanding.
