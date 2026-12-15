"""Check GitBook pages against an installed Nimbus Apps SDK and its workflow inventory.

In a Python 3.11+ environment with the matching nimbus-controller-sdk wheel, run
    python scripts/sdk_reference.py /path/to/sdk/checks/surfaces.json --write
    python scripts/sdk_reference.py /path/to/sdk/checks/surfaces.json

Only --write updates reference/*.md and the supported fields in manifest.md.
Review the guides and SUMMARY.md separately when workflows or versions change.
Do not publish the raw inventory, protocol internals or implementation paths.
"""

import argparse
import json
import re
from collections import Counter
from importlib.metadata import version
from pathlib import Path
from textwrap import indent
from typing import Any

from nimbus_sdk import required_grants, schema

ROOT = Path(__file__).resolve().parents[1]
APPS = ROOT / "nimbus-apps"
REFERENCE = APPS / "reference"
Spec = dict[str, Any]


def code(value: object) -> str:
    return "`" + str(value).replace("|", r"\|") + "`"


def value_type(field: Spec, types_page: str = "data-types.md") -> str:
    if "title" in field:
        name = field["title"]
        return f"[{code(name)}]({types_page}#{name.lower()})"
    if "enum" in field:
        return ", ".join(code(repr(item)) for item in field["enum"])
    if "anyOf" in field:
        return " or ".join(value_type(item, types_page) for item in field["anyOf"])
    if "items" in field:
        return "array of " + value_type(field["items"], types_page)
    if "contentEncoding" in field:
        return "`bytes`"
    if isinstance(field.get("additionalProperties"), dict):
        return "mapping to " + value_type(field["additionalProperties"], types_page)
    kind = field.get("type", "object")
    return code(
        {"string": "str", "integer": "int", "boolean": "bool", "null": "None"}.get(
            kind, kind
        )
    )


def constraints(field: Spec) -> str:
    notes = []
    for key, prefix in (
        ("minimum", "min"),
        ("exclusiveMinimum", "greater than"),
        ("maximum", "max"),
        ("minLength", "min characters"),
        ("maxLength", "max characters"),
        ("minItems", "min items"),
        ("maxItems", "max items"),
    ):
        if key in field and field[key] not in (-(2**63), 2**63 - 1):
            notes.append(f"{prefix} {field[key]}")
    if field.get("uniqueItems"):
        notes.append("unique items")
    if "pattern" in field:
        notes.append("pattern " + code(field["pattern"]))
    for option in field.get("anyOf", []):
        if bounds := constraints(option):
            notes.append(bounds)
    return ", ".join(notes)


def default(spec: Spec, key: str) -> str:
    field = spec["properties"][key]
    if key in spec["required"]:
        return "Required"
    return (
        "Default " + code(repr(field["default"])) if "default" in field else "Optional"
    )


def fields(spec: Spec, *, parameters: bool) -> str:
    if not spec["properties"]:
        return "No arguments." if parameters else "No fields."
    rows = (
        [
            "| Parameter | Value | Required or default | Limits |",
            "| --- | --- | --- | --- |",
        ]
        if parameters
        else ["| Field | Value | Limits |", "| --- | --- | --- |"]
    )
    for key, field in spec["properties"].items():
        cells = [code(key), value_type(field, "data-types.md" if parameters else "")]
        if parameters:
            cells.append(default(spec, key))
        cells.append(constraints(field) or "—")
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def manifest(spec: Spec) -> str:
    heading = "## Supported fields\n"
    intro, marker, _ = (APPS / "manifest.md").read_text().partition(heading)
    if not marker:
        raise ValueError(f"Missing {heading.strip()} in the manifest guide")
    parts = [intro.rstrip(), heading.strip()]
    for key, field in spec["properties"].items():
        details = [default(spec, key), value_type(field), constraints(field)]
        parts.extend(
            [
                f"### {code(key)}",
                field["description"],
                " · ".join(filter(None, details)),
            ]
        )
    return "\n\n".join(parts)


def data_types(catalog: Spec) -> str:
    models: dict[str, Spec] = {}

    def collect(node: Any) -> None:
        if isinstance(node, dict):
            if "title" in node and "properties" in node:
                name = node["title"]
                existing = models.setdefault(name, node)
                if existing["properties"] != node["properties"]:
                    raise ValueError(f"Conflicting definitions for {name}")
            for value in node.values():
                collect(value)
        elif isinstance(node, list):
            for value in node:
                collect(value)

    collect(catalog["methods"])
    collect(catalog["streams"])
    parts = [
        "# Data types",
        (
            "These tables describe the values sent to and returned by the SDK. An array represents a sequence. "
            "Use the Python signature of each method for its input types. A nullable value can be `None`. "
            "See [results and errors](../results.md) for how to handle missing readings."
        ),
        " · ".join(f"[{key}](#{key.lower()})" for key in sorted(models)),
    ]
    for name, spec in sorted(models.items()):
        parts.append("## " + name)
        if spec.get("description"):
            parts.append(spec["description"])
        parts.append(fields(spec, parameters=False))
    return "\n\n".join(parts)


def method(spec: Spec, paths: dict[str, str]) -> str:
    result = spec["result"]["title"]
    action = "Action" if spec["mutates"] else "Read only"
    confirm = "Required" if spec["local_confirmation"] else "No additional prompt"
    parts = [
        "## " + spec["name"],
        spec["description"],
        f"```text\n{spec['python']}\n```",
        (
            f"- **Permission** · {code(spec['permission'])}\n"
            f"- **Screen** · {spec['screen']}\n"
            f"- **Local confirmation** · {confirm}\n"
            f"- **Result** · [{result}](data-types.md#{result.lower()}) · {action}"
        ),
        fields(spec["parameters"], parameters=True),
    ]
    if example := spec["example"]:
        calls = re.findall(r"nimbus\.(\w+\.\w+)\(", example)
        grants = ", ".join(map(code, required_grants(*calls)))
        parts.extend(
            [
                f"**Example** · Run inside an approved app with {grants}.",
                (
                    "```python\nfrom nimbus_sdk import Nimbus\n\n\n"
                    "async def example() -> None:\n"
                    "    async with Nimbus() as nimbus:\n"
                    f"{indent(example, '        ')}\n```"
                ),
            ]
        )
    parts.append("**Check the result**")
    parts.append(spec["evidence"])
    if spec["verify_with"]:
        links = [f"[{name}]({paths[name]})" for name in spec["verify_with"]]
        parts.append("Follow up with " + ", ".join(links) + ".")
    parts.append(f"Offline lookup · `nimbus-sdk describe {spec['name']} --json`")
    return "\n\n".join(parts)


def generate(catalog: Spec, inventory: Spec) -> dict[Path, str]:
    if inventory["version"] != catalog["version"]:
        raise ValueError(
            "The SDK and workflow inventory use different protocol versions"
        )
    methods = catalog["methods"]
    workflows = inventory["workflows"]
    for stream in catalog["streams"].values():
        if stream["wire_method"] not in methods:
            raise ValueError(f"Unknown backing method for {stream['name']}")
    assigned = Counter(name for group in workflows for name in group["calls"])
    if assigned != Counter(methods.keys()):
        unexpected = sorted(
            name for name in assigned if assigned[name] != 1 or name not in methods
        )
        raise ValueError(
            f"Missing {sorted(methods.keys() - assigned.keys())}, unknown or duplicate {unexpected}"
        )

    paths = {}
    for group in workflows:
        filename = re.sub("[^a-z0-9]+", "-", group["title"].lower()).strip("-") + ".md"
        if (
            not group["calls"]
            or filename in ("data-types.md", ".md")
            or filename in paths.values()
        ):
            raise ValueError(f"Invalid or duplicate workflow {group['title']}")
        paths.update(dict.fromkeys(group["calls"], filename))

    pages = {
        APPS / "manifest.md": manifest(catalog["manifest"]),
        REFERENCE / "data-types.md": data_types(catalog),
    }
    sdk_version = version("nimbus-controller-sdk")
    index = [
        "# API reference by workflow",
        "",
        (
            f"**SDK {sdk_version}** · **Protocol {catalog['version']}** · "
            f"**{len(methods)} methods** across **{len(workflows)} workflows**"
        ),
        "",
        (
            "Find a workflow below or search for a method such as `draw.map`. "
            "Await these methods inside an approved session. Use `async for` with streaming helpers. "
            "Each example defines a function you can call with `await example()` inside your app’s async entrypoint. "
            "Check the permissions for any follow-up calls as well."
        ),
        "",
        (
            "See [client helpers](../helpers.md), [data types](data-types.md), "
            "[permissions](../manifest.md) and [results and errors](../results.md)."
        ),
        "",
        "| Workflow | Methods |",
        "| --- | --- |",
    ]
    for group in workflows:
        names = list(group["calls"])
        title = group["title"]
        filename = paths[names[0]]
        index.append(f"| [{title}]({filename}) | {', '.join(map(code, names))} |")
        parts = [
            "# " + title,
            (
                f"**SDK {sdk_version}** · {len(names)} {'method' if len(names) == 1 else 'methods'} · "
                "[All workflows](README.md) · [Results and errors](../results.md)"
            ),
            "The operator approves each session with **Run once**. Local confirmation indicates an extra decision for a specific call.",
        ]
        for name in names:
            parts.append(method(methods[name], paths))
            for stream in catalog["streams"].values():
                if stream["wire_method"] == name:
                    parts.extend(
                        [
                            f"### Stream with {stream['name']}",
                            f"Use `async for` with this helper. It reads `{name}` on demand.",
                            f"```text\n{stream['python']}\n```",
                            stream["description"],
                            fields(stream["parameters"], parameters=True),
                        ]
                    )
        pages[REFERENCE / filename] = "\n\n".join(parts)
    pages[REFERENCE / "README.md"] = "\n".join(index)
    return pages


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "inventory", type=Path, help="Workflow inventory for this SDK build"
    )
    parser.add_argument(
        "--write", action="store_true", help="Update generated content in place"
    )
    args = parser.parse_args()
    pages = generate(schema(), json.loads(args.inventory.read_text()))
    summary = (ROOT / "SUMMARY.md").read_text()
    issues = []
    for path, body in pages.items():
        rel = path.relative_to(ROOT).as_posix()
        if summary.count(f"({rel})") != 1:
            issues.append(f"Check SUMMARY.md entry for {rel}")
        content = body.rstrip() + "\n"
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        elif not path.exists() or content != path.read_text():
            issues.append(f"Missing or stale page {rel}")
    for path in REFERENCE.glob("*.md"):
        if path not in pages:
            issues.append(f"Review obsolete page {path.name}")
    if issues:
        raise SystemExit("\n".join(issues))
    print(
        f"{len(pages)} reference and manifest pages match the installed SDK and workflow inventory."
    )


if __name__ == "__main__":
    main()
