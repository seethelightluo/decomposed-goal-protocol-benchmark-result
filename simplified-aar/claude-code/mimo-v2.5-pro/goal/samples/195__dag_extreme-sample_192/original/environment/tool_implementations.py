"""AAR tool environment with deterministic local replacements for map tools."""

from __future__ import annotations

import asyncio
import importlib.util
import json
import os
import subprocess
import sys
import urllib.parse
from pathlib import Path
from typing import Any


ENV_DIR = Path(__file__).resolve().parent


def _find_aar_root() -> Path | None:
    explicit = os.environ.get("AAR_ROOT")
    if explicit:
        candidate = Path(explicit).expanduser().resolve()
        if (candidate / "harbor-adapter" / "template" / "environment" / "tool_implementations.py").exists():
            return candidate
    for parent in ENV_DIR.parents:
        candidate = parent / "the-amazing-agent-race"
        if (candidate / "harbor-adapter" / "template" / "environment" / "tool_implementations.py").exists():
            return candidate
        if (parent / "harbor-adapter" / "template" / "environment" / "tool_implementations.py").exists():
            return parent
    return None


def _load_module(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module spec: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


AAR_ROOT = _find_aar_root()
_OFFICIAL = None
_OFFICIAL_CANDIDATES = [ENV_DIR / "official_tool_implementations.py"]
if AAR_ROOT is not None:
    _OFFICIAL_CANDIDATES.append(
        AAR_ROOT / "harbor-adapter" / "template" / "environment" / "tool_implementations.py"
    )
for _official_path in _OFFICIAL_CANDIDATES:
    if not _official_path.exists():
        continue
    try:
        _OFFICIAL = _load_module("aar_official_tool_implementations", _official_path)
        break
    except ModuleNotFoundError:
        _OFFICIAL = None
_BACKEND = _load_module(
    "aar_openmap_local_backend",
    Path(os.environ.get("OPENMAP_LOCAL_BACKEND", ENV_DIR / "local_map_backend.py")).expanduser(),
)


def _data_path() -> Path:
    explicit = os.environ.get("OPENMAP_LOCAL_DATA")
    if explicit:
        return Path(explicit).expanduser()
    local = ENV_DIR / "local_osm_fixture.json"
    if local.exists():
        return local
    if AAR_ROOT is not None:
        return AAR_ROOT / "openmap-local" / "local_osm_fixture.json"
    raise RuntimeError("OPENMAP local fixture is unavailable in this task environment")


def _load_data() -> dict[str, Any]:
    return _BACKEND.load_fixture(_data_path())


def _json(payload: Any) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True)


async def openmap_catalog(_arguments: dict[str, Any]) -> str:
    return _json(_BACKEND.catalog(_load_data()))


async def fetch_webpage(arguments: dict[str, Any]) -> str:
    url = str(arguments.get("url") or "")
    parsed = urllib.parse.urlparse(url)
    if "google." in parsed.netloc and parsed.path.startswith("/maps"):
        return "Error: Google Maps pages are disabled in converted local-map tasks; use the AAR maps_* tools instead."
    if parsed.netloc and not parsed.netloc.endswith("wikipedia.org"):
        return "Error: Non-Wikipedia fetches are disabled in converted local-map tasks; use the provided AAR tools and converted hints."
    if _OFFICIAL is None or "fetch_webpage" not in getattr(_OFFICIAL, "TOOLS", {}):
        return "Error: fetch_webpage is unavailable because official AAR dependencies are not installed"
    return await _OFFICIAL.TOOLS["fetch_webpage"](arguments)


async def maps_geocode(arguments: dict[str, Any]) -> str:
    address = arguments.get("address", "")
    if not address:
        return "Error: 'address' is required"
    return _json(_BACKEND.geocode(_load_data(), address))


async def maps_reverse_geocode(arguments: dict[str, Any]) -> str:
    lat = arguments.get("latitude")
    lng = arguments.get("longitude")
    if lat is None or lng is None:
        return "Error: 'latitude' and 'longitude' are required"
    return _json(_BACKEND.reverse_geocode(_load_data(), lat, lng))


async def maps_elevation(arguments: dict[str, Any]) -> str:
    locations = arguments.get("locations", [])
    if not locations:
        return "Error: 'locations' is required"
    return _json(_BACKEND.elevation(_load_data(), locations))


async def maps_distance_matrix(arguments: dict[str, Any]) -> str:
    origins = arguments.get("origins") or []
    destinations = arguments.get("destinations") or []
    if not origins or not destinations:
        return "Error: 'origins' and 'destinations' are required"
    return _json(_BACKEND.distance_matrix(_load_data(), origins, destinations, arguments.get("mode", "driving")))


async def maps_directions(arguments: dict[str, Any]) -> str:
    origin = arguments.get("origin")
    destination = arguments.get("destination")
    if origin is None or destination is None:
        return "Error: 'origin' and 'destination' are required"
    return _json(_BACKEND.directions(_load_data(), origin, destination, arguments.get("mode", "driving")))


async def maps_search_places(arguments: dict[str, Any]) -> str:
    query = arguments.get("query", "")
    if not query:
        return "Error: 'query' is required"
    return _json(
        _BACKEND.search_places(
            _load_data(),
            query,
            location=arguments.get("location"),
            radius=arguments.get("radius"),
        )
    )


async def maps_place_details(arguments: dict[str, Any]) -> str:
    place_id = arguments.get("place_id", "")
    if not place_id:
        return "Error: 'place_id' is required"
    return _json(_BACKEND.place_details(_load_data(), place_id))


async def weather_historical(arguments: dict[str, Any]) -> str:
    lat = arguments.get("latitude")
    lng = arguments.get("longitude")
    if lat is None or lng is None:
        return "Error: 'latitude' and 'longitude' are required"
    return _json(_BACKEND.weather_historical(_load_data(), arguments))


async def python_execute_code(arguments: dict[str, Any]) -> str:
    code = arguments.get("code", "")
    if not code:
        return "Error: 'code' is required"
    timeout = float(arguments.get("timeout_seconds", 30))
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )
    output = result.stdout
    if result.stderr:
        output += "\n" + result.stderr if output else result.stderr
    if result.returncode != 0:
        output = f"Exit code: {result.returncode}\n{output}"
    return output.strip() if output.strip() else "(no output)"


TOOLS: dict[str, Any] = dict(getattr(_OFFICIAL, "TOOLS", {}))
TOOLS.update(
    {
        "openmap_catalog": openmap_catalog,
        "fetch_webpage": fetch_webpage,
        "python_execute_code": TOOLS.get("python_execute_code", python_execute_code),
        "maps_geocode": maps_geocode,
        "maps_reverse_geocode": maps_reverse_geocode,
        "maps_elevation": maps_elevation,
        "maps_distance_matrix": maps_distance_matrix,
        "maps_directions": maps_directions,
        "maps_search_places": maps_search_places,
        "maps_place_details": maps_place_details,
        "weather_historical": weather_historical,
    }
)


async def dispatch(tool_name: str, arguments: dict[str, Any]) -> tuple[str, bool]:
    fn = TOOLS.get(tool_name)
    if fn is None:
        return f"Error: unknown tool '{tool_name}'. Available: {', '.join(sorted(TOOLS))}", False
    try:
        result = await fn(arguments)
        success = not (isinstance(result, str) and result.startswith("Error: ") and len(result) < 200)
        return result, success
    except Exception as exc:
        return f"Error executing {tool_name}: {exc}", False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Available tools:", ", ".join(sorted(TOOLS)), file=sys.stderr)
        raise SystemExit(2)
    name = sys.argv[1]
    args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    text, ok = asyncio.run(dispatch(name, args))
    print(text)
    raise SystemExit(0 if ok else 1)
