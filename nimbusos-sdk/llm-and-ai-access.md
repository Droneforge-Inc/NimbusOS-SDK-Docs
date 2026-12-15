---
description: Find the right SDK version in GitBook and inspect the Python API offline.
---

# LLM and AI Access

## Identify the SDK first

Check the project’s imports before looking up a method. This site contains two generations of the API.

- `nimbus_sdk.Nimbus` uses the [Nimbus Apps SDK](../nimbus-apps/README.md). Start with the [workflow reference](../nimbus-apps/reference/README.md), [manifest](../nimbus-apps/manifest.md) and [operation results](../nimbus-apps/results.md).
- `nimbusos_sdk.NimbusClient` uses the [legacy Python API](python-api/README.md). Its endpoint configuration and publishing commands belong to that client.

For a port, read the [migration guide](../nimbus-apps/migration.md) before translating individual calls.

## Inspect a locally installed Apps SDK

Activate the [project environment](../nimbus-apps/first-app.md) and run these offline commands.

```sh
nimbus-sdk list map --read-only
nimbus-sdk describe draw.map --json
nimbus-sdk grants screen.status screen.show draw.map
nimbus-sdk schema > nimbus-v1.json
```

The installed catalog describes the Python signatures, parameter limits, result schemas and permission requirements for that build. The schema version identifies the protocol. The Python distribution has its own version.

When suggesting code, distinguish a desktop preview from an approved controller session. State the permissions that each example needs. Use [the app checker](../nimbus-apps/first-app.md) and the generated tests before an upload. A successful check cannot confirm a live operation.

## Read the published documentation

| GitBook endpoint | Use |
| --- | --- |
| `<published-site-url>/llms.txt` | Discover pages and their Markdown URLs. |
| `<page-url>.md` | Read one page, including its version context. |
| `<published-site-url>/llms-full.txt` | Retrieve the full set of pages, including the legacy API. |
| `<published-site-url>/~gitbook/mcp` | Connect a compatible MCP client to the documentation. |

Use the page URL from the published index. For a focused query on a page that supports GitBook questions, append an encoded question to its Markdown URL.

```http
GET <page-url>.md?ask=Which%20permission%20does%20draw.map%20require%3F
```

The GitBook MCP server provides documentation. The operator grants a Python app access to a controller separately.
