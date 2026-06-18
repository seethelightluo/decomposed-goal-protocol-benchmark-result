#!/usr/bin/env python3
"""Expose AAR Harbor environment tools to Claude Code over MCP.

The server intentionally reuses the generated Harbor task's
environment/tool_implementations.py file instead of reimplementing the tools.
This keeps Claude Code on the same tool behavior used by the official verifier.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import anyio
import mcp.types as types
from dotenv import load_dotenv
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ENV_FILE = ROOT / ".env"
DEFAULT_TEMPLATE_ENV = ROOT / "harbor-adapter" / "template" / "environment"

ContentList = list[types.ContentBlock]


def _json_content(payload: Any) -> ContentList:
    return [types.TextContent(type="text", text=json.dumps(payload, indent=2))]


def _text_content(text: str) -> ContentList:
    return [types.TextContent(type="text", text=text)]


def _load_dotenv() -> None:
    env_file = Path(os.environ.get("AAR_ENV_FILE", DEFAULT_ENV_FILE))
    if env_file.exists():
        load_dotenv(env_file, override=False)


def _environment_dir() -> Path:
    explicit = os.environ.get("AAR_TOOL_ENVIRONMENT_DIR")
    if explicit:
        path = Path(explicit).expanduser().resolve()
        if not (path / "tool_implementations.py").exists():
            raise RuntimeError(f"AAR_TOOL_ENVIRONMENT_DIR has no tool_implementations.py: {path}")
        return path

    task_dir = os.environ.get("AAR_TASK_DIR")
    if task_dir:
        path = Path(task_dir).expanduser().resolve() / "environment"
        if (path / "tool_implementations.py").exists():
            return path

    cwd_environment = Path.cwd().resolve() / "environment"
    if (cwd_environment / "tool_implementations.py").exists():
        return cwd_environment

    if (DEFAULT_TEMPLATE_ENV / "tool_implementations.py").exists():
        return DEFAULT_TEMPLATE_ENV
    raise RuntimeError("Could not locate an AAR environment/tool_implementations.py")


def _load_tool_module(environment_dir: Path) -> Any:
    module_path = environment_dir / "tool_implementations.py"
    module_name = f"aar_tool_implementations_{abs(hash(str(module_path)))}"
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module spec: {module_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    if not hasattr(module, "TOOLS") or not hasattr(module, "dispatch"):
        raise RuntimeError(f"{module_path} does not expose TOOLS and dispatch")
    return module


def _tool_log_path() -> Path:
    explicit = os.environ.get("AAR_TOOL_LOG")
    if explicit:
        return Path(explicit).expanduser()
    if Path("/app").exists():
        return Path("/app/tool_log.jsonl")
    task_dir = os.environ.get("AAR_TASK_DIR")
    if task_dir:
        return Path(task_dir).expanduser() / "tool_log.jsonl"
    return Path.cwd() / "tool_log.jsonl"


def _answer_path() -> Path:
    explicit = os.environ.get("AAR_ANSWER_PATH")
    if explicit:
        return Path(explicit).expanduser()
    if Path("/app").exists():
        return Path("/app/answer.txt")
    task_dir = os.environ.get("AAR_TASK_DIR")
    if task_dir:
        return Path(task_dir).expanduser() / "answer.txt"
    return Path.cwd() / "answer.txt"


def _log_call(tool_name: str, arguments: dict[str, Any], result: str, success: bool) -> None:
    entry: dict[str, Any] = {
        "tool": tool_name,
        "args": arguments,
        "success": success,
        "result_preview": result[:2000],
        "result_len": len(result),
        "ts": time.time(),
    }
    url = arguments.get("url")
    if isinstance(url, str) and url:
        entry["url"] = url

    log_path = _tool_log_path()
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass


def _object_schema(properties: dict[str, Any], required: list[str] | None = None) -> dict[str, Any]:
    return {
        "type": "object",
        "required": required or [],
        "properties": properties,
        "additionalProperties": True,
    }


TOOL_SCHEMAS: dict[str, dict[str, Any]] = {
    "fetch_webpage": {
        "title": "Fetch Webpage",
        "description": "Fetch a webpage and return markdown. Wikipedia URLs use MediaWiki/API fallbacks where possible.",
        "schema": _object_schema(
            {
                "url": {"type": "string", "description": "URL to fetch"},
                "raw_html": {"type": "boolean", "description": "Return raw HTML instead of markdown"},
            },
            ["url"],
        ),
    },
    "serper_search": {
        "title": "Web Search",
        "description": "Search the web. Uses Serper when configured; otherwise uses local/free fallbacks such as SearXNG, DuckDuckGo, and Wikipedia.",
        "schema": _object_schema(
            {
                "query": {"type": "string", "description": "Search query"},
                "gl": {"type": "string", "description": "Country code, e.g. us"},
                "hl": {"type": "string", "description": "Language code, e.g. en"},
                "num_results": {"type": "integer", "minimum": 1, "maximum": 10},
            },
            ["query"],
        ),
    },
    "maps_geocode": {
        "title": "Maps Geocode",
        "description": "Geocode an address to coordinates. Uses Google Maps when configured, otherwise openrouteservice/Nominatim fallback.",
        "schema": _object_schema({"address": {"type": "string"}}, ["address"]),
    },
    "maps_reverse_geocode": {
        "title": "Maps Reverse Geocode",
        "description": "Reverse geocode latitude/longitude to an address.",
        "schema": _object_schema(
            {"latitude": {"type": "number"}, "longitude": {"type": "number"}},
            ["latitude", "longitude"],
        ),
    },
    "maps_elevation": {
        "title": "Maps Elevation",
        "description": "Get elevation in meters for one or more coordinate pairs.",
        "schema": _object_schema(
            {
                "locations": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["latitude", "longitude"],
                        "properties": {
                            "latitude": {"type": "number"},
                            "longitude": {"type": "number"},
                        },
                    },
                }
            },
            ["locations"],
        ),
    },
    "maps_distance_matrix": {
        "title": "Maps Distance Matrix",
        "description": "Compute travel distances and durations between origins and destinations.",
        "schema": _object_schema(
            {
                "origins": {"type": "array", "items": {"type": "string"}},
                "destinations": {"type": "array", "items": {"type": "string"}},
                "mode": {"type": "string", "enum": ["driving", "walking", "bicycling", "cycling", "transit"]},
            },
            ["origins", "destinations"],
        ),
    },
    "maps_directions": {
        "title": "Maps Directions",
        "description": "Get route summary and steps between two places.",
        "schema": _object_schema(
            {
                "origin": {"type": "string"},
                "destination": {"type": "string"},
                "mode": {"type": "string", "enum": ["driving", "walking", "bicycling", "cycling", "transit"]},
            },
            ["origin", "destination"],
        ),
    },
    "maps_search_places": {
        "title": "Maps Search Places",
        "description": "Search for places by text query, optionally biased by location/radius.",
        "schema": _object_schema(
            {
                "query": {"type": "string"},
                "location": {
                    "oneOf": [
                        {"type": "string"},
                        {
                            "type": "object",
                            "properties": {
                                "latitude": {"type": "number"},
                                "longitude": {"type": "number"},
                            },
                        },
                    ]
                },
                "radius": {"type": "integer"},
            },
            ["query"],
        ),
    },
    "maps_place_details": {
        "title": "Maps Place Details",
        "description": "Fetch details for a place identifier or fallback place query.",
        "schema": _object_schema({"place_id": {"type": "string"}}, ["place_id"]),
    },
    "countries_population": {
        "title": "Country Population",
        "description": "Get country population from REST Countries.",
        "schema": _object_schema({"country": {"type": "string"}}, ["country"]),
    },
    "countries_area": {
        "title": "Country Area",
        "description": "Get country area in square kilometers from REST Countries.",
        "schema": _object_schema({"country": {"type": "string"}}, ["country"]),
    },
    "weather_historical": {
        "title": "Historical Weather",
        "description": "Get historical weather from Open-Meteo archive.",
        "schema": _object_schema(
            {
                "latitude": {"type": "number"},
                "longitude": {"type": "number"},
                "start_date": {"type": "string"},
                "end_date": {"type": "string"},
                "date": {"type": "string"},
            },
            ["latitude", "longitude"],
        ),
    },
    "weather_forecast": {
        "title": "Weather Forecast",
        "description": "Get forecast weather from Open-Meteo.",
        "schema": _object_schema(
            {"latitude": {"type": "number"}, "longitude": {"type": "number"}},
            ["latitude", "longitude"],
        ),
    },
    "python_execute_code": {
        "title": "Python Execute Code",
        "description": "Execute small Python snippets for arithmetic, date calculations, and transformations.",
        "schema": _object_schema(
            {
                "code": {"type": "string"},
                "timeout_seconds": {"type": "number", "minimum": 0.1},
            },
            ["code"],
        ),
    },
    "openmap_catalog": {
        "title": "OpenMap Local Catalog",
        "description": "List the deterministic local open-map fixture locations, POI categories, and supported metrics.",
        "schema": _object_schema({}),
    },
    "openmap_local_metric": {
        "title": "OpenMap Local Metric",
        "description": "Run one deterministic local open-map metric for AAR-local samples.",
        "schema": _object_schema(
            {
                "metric": {
                    "type": "string",
                    "enum": [
                        "elevation_m",
                        "nearby_poi_count",
                        "nearby_poi_diversity",
                        "route_distance_km",
                        "route_duration_min",
                    ],
                },
                "arguments": {"type": "object"},
            },
            ["metric", "arguments"],
        ),
    },
}


def _mcp_tools(tool_names: list[str]) -> list[types.Tool]:
    tools: list[types.Tool] = []
    tools.append(
        types.Tool(
            name="aar_provider_status",
            title="AAR Provider Status",
            description="Show which search and map providers are configured for this AAR tool server without printing secret values.",
            inputSchema=_object_schema({}),
        )
    )
    for name in sorted(tool_names):
        meta = TOOL_SCHEMAS.get(name)
        if meta is None:
            meta = {
                "title": name.replace("_", " ").title(),
                "description": f"Run the AAR benchmark tool {name}.",
                "schema": _object_schema({}),
            }
        tools.append(
            types.Tool(
                name=name,
                title=meta["title"],
                description=meta["description"],
                inputSchema=meta["schema"],
            )
        )
    tools.append(
        types.Tool(
            name="submit_answer",
            title="Submit AAR Answer",
            description="Write the final single digit answer to the configured AAR answer file.",
            inputSchema=_object_schema(
                {"answer": {"type": "string", "pattern": "^[0-9]$"}},
                ["answer"],
            ),
        )
    )
    return tools


def _provider_summary() -> dict[str, Any]:
    def present(name: str) -> bool:
        return bool(os.environ.get(name))

    return {
        "environment_dir": str(_environment_dir()),
        "tool_log": str(_tool_log_path()),
        "answer_path": str(_answer_path()),
        "search": {
            "serper": present("SERPER_API_KEY"),
            "searxng_base_url": os.environ.get("SEARXNG_BASE_URL") or None,
            "duckduckgo_search_url": os.environ.get("DUCKDUCKGO_SEARCH_URL") or None,
            "provider_order": os.environ.get("AAR_SEARCH_PROVIDER_ORDER") or None,
        },
        "maps": {
            "google_maps": present("GOOGLE_API_KEY"),
            "openrouteservice": present("OPENROUTESERVICE_API_KEY") or present("HEIGIT_OPENROUTESERVICE_API_KEY"),
            "openrouteservice_base_url": os.environ.get("OPENROUTESERVICE_BASE_URL") or None,
            "nominatim_base_url": os.environ.get("NOMINATIM_BASE_URL") or None,
            "osrm_base_url": os.environ.get("OSRM_BASE_URL") or None,
            "opentopo_base_url": os.environ.get("OPENTOPO_BASE_URL") or None,
            "opentopo_dataset": os.environ.get("OPENTOPO_DATASET") or None,
        },
    }


def build_server() -> Server:
    _load_dotenv()
    environment_dir = _environment_dir()
    module = _load_tool_module(environment_dir)
    tool_names = sorted(module.TOOLS)
    server = Server("aar-official-tools")

    @server.list_tools()
    async def list_tools() -> list[types.Tool]:
        return _mcp_tools(tool_names)

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any] | None) -> ContentList:
        args = arguments or {}
        if name == "submit_answer":
            answer = str(args.get("answer", "")).strip()
            if len(answer) != 1 or answer not in "0123456789":
                raise ValueError("'answer' must be a single digit 0-9")
            path = _answer_path()
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(answer, encoding="utf-8")
            return _json_content({"ok": True, "answer_path": str(path), "answer": answer})

        if name == "aar_provider_status":
            return _json_content(_provider_summary())
        if name not in module.TOOLS:
            raise ValueError(f"Unknown AAR tool: {name}")
        result, success = await module.dispatch(name, args)
        _log_call(name, args, result, success)
        return _text_content(result)

    return server


async def run_stdio() -> None:
    server = build_server()
    async with stdio_server() as streams:
        await server.run(streams[0], streams[1], server.create_initialization_options())


def _print_status() -> None:
    _load_dotenv()
    environment_dir = _environment_dir()
    module = _load_tool_module(environment_dir)
    payload = _provider_summary()
    payload["tools"] = sorted(module.TOOLS)
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", action="store_true", help="Print loaded tool/provider status and exit")
    args = parser.parse_args()
    if args.status:
        _print_status()
        return 0
    anyio.run(run_stdio)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
