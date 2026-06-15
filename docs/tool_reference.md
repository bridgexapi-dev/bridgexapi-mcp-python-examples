# BridgeXAPI MCP Tool Reference

# Tool Reference

BridgeXAPI MCP exposes messaging execution capabilities through a collection of structured tools.

Unlike traditional REST APIs that expose isolated endpoints, MCP tools expose execution semantics that autonomous systems can reason about before execution begins.

The execution lifecycle follows:

```
DISCOVER

↓

PLAN

↓

VALIDATE

↓

EXECUTE

↓

OBSERVE
```

Each tool belongs to one of these execution stages.

---

# list_capabilities()

## Stage

DISCOVER

Returns the capabilities exposed by the BridgeXAPI messaging execution layer.

Example:

```
list_capabilities()
```

Typical response contains:

* platform interface
* execution lifecycle
* capability model
* available execution stages
* messaging philosophy

This tool allows AI systems to understand the platform before execution.

---

# list_execution_pipeline()

## Stage

DISCOVER

Returns the default messaging execution pipeline.

Example:

```
list_execution_pipeline()
```

Typical response contains:

* discovery stage
* planning stage
* validation stage
* execution stage
* observation stage

The execution pipeline describes how messaging flows through BridgeXAPI infrastructure.

---

# plan_message_execution()

## Stage

PLAN

Constructs an execution strategy without dispatching traffic.

Example:

```
plan_message_execution(
    objective="lowest_cost",
    execution_scope="public"
)
```

Typical response contains:

* eligible_routes
* estimated_routes
* recommended_execution
* execution_pipeline
* execution_scope

Planning never sends messages.

It only constructs an execution strategy.

---

# send_sms()

## Stage

EXECUTE

Dispatches messaging through the selected BridgeXAPI execution route.

Example:

```
send_sms(
    route_id=4,
    destination="+31612345678",
    message="Hello"
)
```

Typical response contains:

* execution_status
* order_id
* route_id
* bx_message_ids
* balance_after
* observation_targets
* next_recommended_tool

Execution transitions directly into observation.

---

# get_delivery_report()

## Stage

OBSERVE

Retrieves delivery state for a single BridgeXAPI message.

Example:

```
get_delivery_report(
    bx_message_id="..."
)
```

Typical response contains:

* delivery_state
* delivery_timestamp
* execution_complete
* observation_status

Observation reconstructs execution state after dispatch.

---

# get_order_summary()

## Stage

OBSERVE

Returns aggregated execution information for a messaging order.

Example:

```
get_order_summary(
    order_id="..."
)
```

Typical response contains:

* execution_status
* submitted_messages
* delivered_messages
* failed_messages
* pending_messages
* execution_complete

This tool provides high-level execution visibility across an order.

---

# get_order_delivery_reports()

## Stage

OBSERVE

Returns delivery reports for all messages associated with a BridgeXAPI order.

Example:

```
get_order_delivery_reports(
    order_id="..."
)
```

Typical response contains:

* bx_message_ids
* delivery_state
* timestamps
* execution_status

This tool allows autonomous systems to reconstruct messaging outcomes after execution.

---

# Execution Philosophy

BridgeXAPI MCP is designed around execution reasoning rather than endpoint invocation.

Instead of treating messaging as a single API call, autonomous systems discover capabilities, construct execution strategies, validate execution conditions, dispatch messaging and observe delivery state through a deterministic execution lifecycle.

```
Discover

↓

Plan

↓

Validate

↓

Execute

↓

Observe
```

The execution engine remains identical.

The interface becomes AI-native.

Humans browse documentation.

AI agents discover capabilities.
