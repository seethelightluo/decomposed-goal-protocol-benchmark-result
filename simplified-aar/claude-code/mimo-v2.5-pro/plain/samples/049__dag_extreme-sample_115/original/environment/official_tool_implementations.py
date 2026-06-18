"""Standalone tool implementations for AAR (The Amazing Agent Race) Harbor adapter.

These are self-contained versions of the AAR tools that work
inside Docker containers without the full MCP server infrastructure.
"""

from __future__ import annotations

import asyncio
import html as _html
import json
import math
import os
import re as _re
import subprocess
import sys
import urllib.parse as _urlparse
import urllib.request as _urlrequest
from typing import Any

import httpx
import markdownify


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", "")
SERPER_API_KEY = os.environ.get("SERPER_API_KEY", "")
SEARXNG_BASE_URL = os.environ.get("SEARXNG_BASE_URL", "").rstrip("/")
DUCKDUCKGO_SEARCH_URL = os.environ.get(
    "DUCKDUCKGO_SEARCH_URL", "https://html.duckduckgo.com/html/"
)
OPENROUTESERVICE_API_KEY = (
    os.environ.get("OPENROUTESERVICE_API_KEY")
    or os.environ.get("HEIGIT_OPENROUTESERVICE_API_KEY")
    or ""
)
OPENROUTESERVICE_BASE_URL = os.environ.get(
    "OPENROUTESERVICE_BASE_URL", "https://api.openrouteservice.org"
).rstrip("/")
NOMINATIM_BASE_URL = os.environ.get(
    "NOMINATIM_BASE_URL", "https://nominatim.openstreetmap.org"
).rstrip("/")

OSRM_BASE_URL = os.environ.get(
    "OSRM_BASE_URL", "https://router.project-osrm.org"
).rstrip("/")
OPENTOPO_BASE_URL = os.environ.get(
    "OPENTOPO_BASE_URL", "https://api.opentopodata.org"
).rstrip("/")
OPENTOPO_DATASET = os.environ.get(
    "OPENTOPO_DATASET", "aster30m"
)


async def _get(
    url: str,
    params: dict[str, Any] | None = None,
    *,
    headers: dict[str, str] | None = None,
) -> Any:
    async with httpx.AsyncClient(timeout=30, headers=headers) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        return resp.json()


async def _post(url: str, *, json_data: dict[str, Any] | None = None,
                headers: dict[str, str] | None = None) -> Any:
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, json=json_data, headers=headers)
        resp.raise_for_status()
        return resp.json()


async def _get_text(
    url: str,
    params: dict[str, Any] | None = None,
    *,
    headers: dict[str, str] | None = None,
) -> str:
    async with httpx.AsyncClient(timeout=30, headers=headers, follow_redirects=True) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        return resp.text


def _stdlib_get_text(
    url: str,
    params: dict[str, Any] | None = None,
    *,
    headers: dict[str, str] | None = None,
    timeout: float = 30,
) -> str:
    if params:
        separator = "&" if "?" in url else "?"
        url = f"{url}{separator}{_urlparse.urlencode(params)}"
    req = _urlrequest.Request(url, headers=headers or {})
    with _urlrequest.urlopen(req, timeout=timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def _stdlib_get_json(
    url: str,
    params: dict[str, Any] | None = None,
    *,
    headers: dict[str, str] | None = None,
    timeout: float = 30,
) -> Any:
    return json.loads(
        _stdlib_get_text(url, params=params, headers=headers, timeout=timeout)
    )


def _ors_headers() -> dict[str, str]:
    return {"Authorization": OPENROUTESERVICE_API_KEY, "Content-Type": "application/json"}


def _fallback_user_agent() -> str:
    return os.environ.get("AAR_NOMINATIM_USER_AGENT") or _API_UA


def _map_profile(mode: str | None) -> str:
    value = str(mode or "driving").lower()
    return {
        "driving": "driving-car",
        "walking": "foot-walking",
        "bicycling": "cycling-regular",
        "cycling": "cycling-regular",
        "transit": "driving-car",
    }.get(value, "driving-car")


def _latlng_payload(latitude: float, longitude: float) -> dict[str, float]:
    return {"lat": latitude, "lng": longitude}


def _normalise_ors_feature(feature: dict[str, Any]) -> dict[str, Any]:
    coords = feature.get("geometry", {}).get("coordinates") or []
    lon = float(coords[0]) if len(coords) >= 2 else None
    lat = float(coords[1]) if len(coords) >= 2 else None
    props = feature.get("properties") or {}
    return {
        "formatted_address": props.get("label") or props.get("name"),
        "place_id": props.get("id") or props.get("gid"),
        "geometry": {"location": _latlng_payload(lat, lon)} if lat is not None and lon is not None else {},
        "properties": props,
        "provider": "openrouteservice",
    }


def _normalise_nominatim_result(item: dict[str, Any]) -> dict[str, Any]:
    lat = float(item["lat"]) if item.get("lat") is not None else None
    lon = float(item["lon"]) if item.get("lon") is not None else None
    return {
        "formatted_address": item.get("display_name"),
        "place_id": f"nominatim:{item.get('osm_type')}:{item.get('osm_id')}",
        "geometry": {"location": _latlng_payload(lat, lon)} if lat is not None and lon is not None else {},
        "address_components": item.get("address") or {},
        "provider": "nominatim",
    }


async def _fallback_geocode(address: str, *, limit: int = 5) -> dict[str, Any]:
    if OPENROUTESERVICE_API_KEY:
        data = await _get(
            f"{OPENROUTESERVICE_BASE_URL}/geocode/search",
            params={"api_key": OPENROUTESERVICE_API_KEY, "text": address, "size": limit},
        )
        return {
            "status": "OK" if data.get("features") else "ZERO_RESULTS",
            "provider": "openrouteservice",
            "results": [_normalise_ors_feature(feature) for feature in data.get("features", [])],
            "raw": data,
        }
    data = await _get(
        f"{NOMINATIM_BASE_URL}/search",
        params={"q": address, "format": "json", "limit": limit, "addressdetails": 1},
        headers={"User-Agent": _fallback_user_agent()},
    )
    return {
        "status": "OK" if data else "ZERO_RESULTS",
        "provider": "nominatim",
        "results": [_normalise_nominatim_result(item) for item in data],
        "raw": data,
    }


async def _fallback_reverse_geocode(latitude: float, longitude: float) -> dict[str, Any]:
    if OPENROUTESERVICE_API_KEY:
        data = await _get(
            f"{OPENROUTESERVICE_BASE_URL}/geocode/reverse",
            params={
                "api_key": OPENROUTESERVICE_API_KEY,
                "point.lat": latitude,
                "point.lon": longitude,
                "size": 5,
            },
        )
        return {
            "status": "OK" if data.get("features") else "ZERO_RESULTS",
            "provider": "openrouteservice",
            "results": [_normalise_ors_feature(feature) for feature in data.get("features", [])],
            "raw": data,
        }
    data = await _get(
        f"{NOMINATIM_BASE_URL}/reverse",
        params={
            "lat": latitude,
            "lon": longitude,
            "format": "json",
            "addressdetails": 1,
        },
        headers={"User-Agent": _fallback_user_agent()},
    )
    result = _normalise_nominatim_result(data) if isinstance(data, dict) else {}
    return {
        "status": "OK" if result else "ZERO_RESULTS",
        "provider": "nominatim",
        "results": [result] if result else [],
        "raw": data,
    }


def _parse_coordinate_string(value: str) -> tuple[float, float] | None:
    match = _re.match(r"^\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*$", value)
    if not match:
        return None
    return float(match.group(1)), float(match.group(2))


async def _coordinate_from_any(value: Any) -> tuple[float, float]:
    if isinstance(value, dict):
        lat = value.get("latitude", value.get("lat"))
        lng = value.get("longitude", value.get("lng", value.get("lon")))
        if lat is not None and lng is not None:
            return float(lat), float(lng)
    parsed = _parse_coordinate_string(str(value))
    if parsed is not None:
        return parsed
    data = await _fallback_geocode(str(value), limit=1)
    results = data.get("results") or []
    if not results:
        raise ValueError(f"Could not geocode location: {value}")
    loc = results[0].get("geometry", {}).get("location", {})
    return float(loc["lat"]), float(loc["lng"])


def _haversine_meters(a: tuple[float, float], b: tuple[float, float]) -> float:
    lat1, lon1 = math.radians(a[0]), math.radians(a[1])
    lat2, lon2 = math.radians(b[0]), math.radians(b[1])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * 6_371_000 * math.asin(math.sqrt(h))




def _osrm_profile(mode: str | None) -> str | None:
    value = str(mode or "driving").lower()
    if value in {"driving", "car"}:
        return "driving"
    return None


def _osrm_coord_string(coords: list[tuple[float, float]]) -> str:
    return ";".join(f"{lng},{lat}" for lat, lng in coords)


def _google_distance_text(meters: float | None) -> dict[str, Any] | None:
    if meters is None:
        return None
    return {"value": meters, "text": f"{meters / 1000:.2f} km"}


def _google_duration_text(seconds: float | None) -> dict[str, Any] | None:
    if seconds is None:
        return None
    return {"value": seconds, "text": f"{seconds / 60:.1f} mins"}


async def _opentopo_elevation(locations: list[dict[str, Any]]) -> dict[str, Any]:
    location_param = "|".join(
        f"{float(loc['latitude'])},{float(loc['longitude'])}" for loc in locations
    )
    data = await _get(
        f"{OPENTOPO_BASE_URL}/v1/{OPENTOPO_DATASET}",
        params={"locations": location_param},
        headers={"User-Agent": _fallback_user_agent()},
    )
    results = []
    for item in data.get("results", []):
        loc = item.get("location") or {}
        results.append(
            {
                "elevation": item.get("elevation"),
                "location": _latlng_payload(float(loc.get("lat")), float(loc.get("lng")))
                if loc.get("lat") is not None and loc.get("lng") is not None
                else loc,
                "provider": "opentopodata",
                "dataset": item.get("dataset") or OPENTOPO_DATASET,
                "raw": item,
            }
        )
    return {
        "status": data.get("status") or ("OK" if results else "ZERO_RESULTS"),
        "provider": "opentopodata",
        "results": results,
        "raw": data,
    }


async def _osrm_distance_matrix(
    origins: list[Any],
    destinations: list[Any],
    *,
    mode: str | None,
) -> dict[str, Any]:
    profile = _osrm_profile(mode)
    if profile is None:
        raise ValueError("OSRM fallback only supports driving mode without an OpenRouteService key")
    origin_coords = [await _coordinate_from_any(origin) for origin in origins]
    destination_coords = [await _coordinate_from_any(destination) for destination in destinations]
    coords = origin_coords + destination_coords
    source_indexes = ";".join(str(i) for i in range(len(origin_coords)))
    destination_indexes = ";".join(str(i) for i in range(len(origin_coords), len(coords)))
    data = await _get(
        f"{OSRM_BASE_URL}/table/v1/{profile}/{_osrm_coord_string(coords)}",
        params={
            "sources": source_indexes,
            "destinations": destination_indexes,
            "annotations": "distance,duration",
        },
        headers={"User-Agent": _fallback_user_agent()},
    )
    distances = data.get("distances") or []
    durations = data.get("durations") or []
    rows = []
    for row_index, distance_row in enumerate(distances):
        elements = []
        for col_index, distance in enumerate(distance_row):
            duration = (
                durations[row_index][col_index]
                if row_index < len(durations) and col_index < len(durations[row_index])
                else None
            )
            elements.append(
                {
                    "status": "OK" if distance is not None else "ZERO_RESULTS",
                    "distance": _google_distance_text(distance),
                    "duration": _google_duration_text(duration),
                }
            )
        rows.append({"elements": elements})
    return {
        "status": "OK" if data.get("code") == "Ok" else data.get("code", "UNKNOWN"),
        "provider": "osrm",
        "origin_addresses": [str(o) for o in origins],
        "destination_addresses": [str(d) for d in destinations],
        "rows": rows,
        "raw": data,
    }


async def _osrm_directions(
    origin: Any,
    destination: Any,
    *,
    mode: str | None,
) -> dict[str, Any]:
    profile = _osrm_profile(mode)
    if profile is None:
        raise ValueError("OSRM fallback only supports driving mode without an OpenRouteService key")
    origin_coord = await _coordinate_from_any(origin)
    destination_coord = await _coordinate_from_any(destination)
    data = await _get(
        f"{OSRM_BASE_URL}/route/v1/{profile}/{_osrm_coord_string([origin_coord, destination_coord])}",
        params={"overview": "false", "steps": "true"},
        headers={"User-Agent": _fallback_user_agent()},
    )
    routes_payload = []
    for route in data.get("routes", []):
        steps = []
        for leg in route.get("legs", []):
            for step in leg.get("steps", []):
                maneuver = step.get("maneuver") or {}
                instruction = step.get("name") or maneuver.get("type") or "continue"
                steps.append(
                    {
                        "instructions": instruction,
                        "distance": _google_distance_text(step.get("distance")),
                        "duration": _google_duration_text(step.get("duration")),
                        "travel_mode": profile,
                        "maneuver": maneuver,
                    }
                )
        routes_payload.append(
            {
                "summary": profile,
                "distance": _google_distance_text(route.get("distance")),
                "duration": _google_duration_text(route.get("duration")),
                "steps": steps,
                "provider": "osrm",
            }
        )
    return {
        "status": "OK" if data.get("code") == "Ok" else data.get("code", "UNKNOWN"),
        "provider": "osrm",
        "routes": routes_payload,
        "raw": data,
    }


def _strip_html(text: str) -> str:
    text = _re.sub(r"<[^>]+>", " ", text)
    text = _re.sub(r"\s+", " ", text)
    return _html.unescape(text.strip())


def _decode_duckduckgo_href(href: str) -> str:
    parsed = _urlparse.urlparse(href)
    query = _urlparse.parse_qs(parsed.query)
    if query.get("uddg"):
        return query["uddg"][0]
    return href


def _parse_duckduckgo_html(html: str, *, num_results: int) -> dict[str, Any]:
    if "anomaly.js" in html or "challenge-form" in html:
        return {"provider": "duckduckgo_html", "organic": [], "blocked": True}
    results: list[dict[str, Any]] = []
    pattern = _re.compile(
        r'<a[^>]+class="[^"]*result__a[^"]*"[^>]+href="([^"]+)"[^>]*>(.*?)</a>',
        _re.IGNORECASE | _re.DOTALL,
    )
    for match in pattern.finditer(html):
        href = _decode_duckduckgo_href(_urlparse.unquote(match.group(1)))
        title = _strip_html(match.group(2))
        if not href or not title:
            continue
        results.append({"title": title, "link": href, "snippet": ""})
        if len(results) >= num_results:
            break
    return {"provider": "duckduckgo_html", "organic": results}


async def _wikipedia_search(arguments: dict[str, Any], *, num_results: int) -> dict[str, Any]:
    query = str(arguments.get("query") or "").strip()
    language = str(arguments.get("wiki_language") or arguments.get("hl") or "en")
    if len(language) > 8 or not _re.match(r"^[a-z-]+$", language):
        language = "en"
    data = await _get(
        f"https://{language}.wikipedia.org/w/api.php",
        params={
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": num_results,
            "format": "json",
        },
        headers={"User-Agent": _fallback_user_agent()},
    )
    results = []
    for item in (data.get("query", {}).get("search") or [])[:num_results]:
        title = item.get("title") or ""
        results.append(
            {
                "title": title,
                "link": f"https://{language}.wikipedia.org/wiki/{_urlparse.quote(title.replace(' ', '_'))}",
                "snippet": _strip_html(item.get("snippet") or ""),
            }
        )
    return {"provider": "wikipedia_api", "organic": results, "raw": data}


async def _free_web_search(arguments: dict[str, Any], *, num_results: int) -> dict[str, Any]:
    query = str(arguments.get("query") or "").strip()
    if SEARXNG_BASE_URL:
        data = await _get(
            f"{SEARXNG_BASE_URL}/search",
            params={
                "q": query,
                "format": "json",
                "categories": "general",
                "language": arguments.get("hl", "en"),
            },
            headers={"User-Agent": _fallback_user_agent()},
        )
        results = []
        for item in (data.get("results") or [])[:num_results]:
            results.append(
                {
                    "title": item.get("title"),
                    "link": item.get("url"),
                    "snippet": item.get("content") or "",
                }
            )
        return {"provider": "searxng", "organic": results, "raw": data}
    html = await _get_text(
        DUCKDUCKGO_SEARCH_URL,
        params={"q": query, "kl": arguments.get("gl", "us-en")},
        headers={"User-Agent": _BROWSER_UA},
    )
    duck = _parse_duckduckgo_html(html, num_results=num_results)
    if duck.get("organic"):
        return duck
    wiki = await _wikipedia_search(arguments, num_results=num_results)
    wiki["fallback_from"] = duck
    return wiki


# ---------------------------------------------------------------------------
# fetch_webpage
# ---------------------------------------------------------------------------

_WIKIPEDIA_RE = _re.compile(
    r"https?://([a-z]{2,3}(?:-[a-z]+)?)\.(?:m\.)?wikipedia\.org/wiki/(.+)"
)

_BROWSER_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

_API_UA = os.environ.get("AAR_NOMINATIM_USER_AGENT") or "GraphyAgentAAR/0.5 local benchmark"


def _clean_markdown(md: str) -> str:
    clean_lines: list[str] = []
    for line in md.splitlines():
        stripped = line.strip()
        if stripped.startswith((".mw-parser-output", "@media", "html.skin-theme")):
            continue
        clean_lines.append(line)
    md = "\n".join(clean_lines)
    md = _re.sub(r"\n{4,}", "\n\n\n", md)
    return md.strip()


async def _fetch_wikipedia_html(lang: str, title: str) -> str:
    url = f"https://{lang}.wikipedia.org/wiki/{title}"
    html = _stdlib_get_text(url, headers={"User-Agent": _BROWSER_UA})
    md = markdownify.markdownify(
        html, heading_style="ATX", strip=["img", "script", "style"]
    )
    md = _clean_markdown(md)
    page_title = _urlparse.unquote(title).replace("_", " ")
    md = f"# {page_title}\n\n" + md
    if len(md) > 100_000:
        md = md[:100_000] + "\n\n... [truncated]"
    return md


async def _fetch_wikipedia(lang: str, title: str) -> str:
    """Fetch a Wikipedia page, falling back from API to normal HTML."""
    api_url = f"https://{lang}.wikipedia.org/w/api.php"
    params = {
        "action": "parse",
        "page": _urlparse.unquote(title),
        "format": "json",
        "prop": "text|categories",
        "redirects": "1",
    }
    try:
        data = _stdlib_get_json(api_url, params=params, headers={"User-Agent": _API_UA})
    except Exception:
        return await _fetch_wikipedia_html(lang, title)

    if "error" in data:
        return await _fetch_wikipedia_html(lang, title)

    parse = data.get("parse", {})
    html = parse.get("text", {}).get("*", "")

    md = markdownify.markdownify(
        html, heading_style="ATX", strip=["img", "script", "style"]
    )
    md = _clean_markdown(md)

    page_title = parse.get("title", title)
    header = f"# {page_title}\n\n"
    md = header + md

    if len(md) > 100_000:
        md = md[:100_000] + "\n\n... [truncated]"
    return md


async def fetch_webpage(arguments: dict[str, Any]) -> str:
    url = arguments.get("url", "")
    if not url:
        return "Error: 'url' is required"

    # Use MediaWiki API for Wikipedia URLs (avoids 403 blocks)
    m = _WIKIPEDIA_RE.match(url)
    if m:
        lang, title = m.group(1), m.group(2)
        # Strip fragment/query
        title = title.split("?")[0].split("#")[0]
        return await _fetch_wikipedia(lang, title)

    parsed = _urlparse.urlparse(url)
    if parsed.netloc.endswith("wikipedia.org") and parsed.path == "/w/api.php":
        query = _urlparse.parse_qs(parsed.query)
        lang = parsed.netloc.split(".")[0]
        page = (query.get("page") or query.get("titles") or [""])[0]
        if page:
            return await _fetch_wikipedia(lang, page)

    # Regular fetch for non-Wikipedia URLs
    async with httpx.AsyncClient(
        timeout=30,
        follow_redirects=True,
        headers={"User-Agent": _BROWSER_UA},
    ) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        html = resp.text

    raw_html = arguments.get("raw_html", False)
    if raw_html:
        return html

    md = markdownify.markdownify(html, heading_style="ATX", strip=["img", "script", "style"])
    if len(md) > 100_000:
        md = md[:100_000] + "\n\n... [truncated]"
    return md


# ---------------------------------------------------------------------------
# serper_search
# ---------------------------------------------------------------------------

async def serper_search(arguments: dict[str, Any]) -> str:
    query = arguments.get("query", "")
    if not query:
        return "Error: 'query' is required"

    num_results = int(arguments.get("num_results", 5))
    if not SERPER_API_KEY:
        data = await _free_web_search(arguments, num_results=num_results)
        return json.dumps(data, indent=2)

    payload = {
        "q": query,
        "gl": arguments.get("gl", "us"),
        "hl": arguments.get("hl", "en"),
        "num": num_results,
    }
    data = await _post(
        "https://google.serper.dev/search",
        json_data=payload,
        headers={"X-API-KEY": SERPER_API_KEY, "Content-Type": "application/json"},
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_geocode
# ---------------------------------------------------------------------------

async def maps_geocode(arguments: dict[str, Any]) -> str:
    address = arguments.get("address", "")
    if not address:
        return "Error: 'address' is required"
    if not GOOGLE_API_KEY:
        return json.dumps(await _fallback_geocode(address), indent=2)
    data = await _get(
        "https://maps.googleapis.com/maps/api/geocode/json",
        params={"address": address, "key": GOOGLE_API_KEY},
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_reverse_geocode
# ---------------------------------------------------------------------------

async def maps_reverse_geocode(arguments: dict[str, Any]) -> str:
    lat = arguments.get("latitude")
    lng = arguments.get("longitude")
    if lat is None or lng is None:
        return "Error: 'latitude' and 'longitude' are required"
    if not GOOGLE_API_KEY:
        return json.dumps(await _fallback_reverse_geocode(float(lat), float(lng)), indent=2)
    data = await _get(
        "https://maps.googleapis.com/maps/api/geocode/json",
        params={"latlng": f"{lat},{lng}", "key": GOOGLE_API_KEY},
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_elevation
# ---------------------------------------------------------------------------

async def maps_elevation(arguments: dict[str, Any]) -> str:
    locations = arguments.get("locations", [])
    if not locations:
        return "Error: 'locations' is required (list of {latitude, longitude})"
    if not GOOGLE_API_KEY:
        if not OPENROUTESERVICE_API_KEY:
            return json.dumps(await _opentopo_elevation(locations), indent=2)
        results = []
        for loc in locations:
            lat = float(loc["latitude"])
            lng = float(loc["longitude"])
            data = await _post(
                f"{OPENROUTESERVICE_BASE_URL}/elevation/point",
                json_data={"format_in": "point", "geometry": [lng, lat]},
                headers=_ors_headers(),
            )
            geometry = data.get("geometry") or []
            elevation = geometry[2] if len(geometry) >= 3 else data.get("elevation")
            results.append(
                {
                    "elevation": elevation,
                    "location": _latlng_payload(lat, lng),
                    "provider": "openrouteservice",
                    "raw": data,
                }
            )
        return json.dumps({"status": "OK", "provider": "openrouteservice", "results": results}, indent=2)
    loc_str = "|".join(f"{loc['latitude']},{loc['longitude']}" for loc in locations)
    data = await _get(
        "https://maps.googleapis.com/maps/api/elevation/json",
        params={"locations": loc_str, "key": GOOGLE_API_KEY},
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_distance_matrix
# ---------------------------------------------------------------------------

async def maps_distance_matrix(arguments: dict[str, Any]) -> str:
    origins = arguments.get("origins", [])
    destinations = arguments.get("destinations", [])
    if not origins or not destinations:
        return "Error: 'origins' and 'destinations' are required"
    if not GOOGLE_API_KEY:
        if not OPENROUTESERVICE_API_KEY:
            try:
                return json.dumps(
                    await _osrm_distance_matrix(origins, destinations, mode=arguments.get("mode")),
                    indent=2,
                )
            except Exception as exc:
                return f"Error: maps_distance_matrix fallback failed: {exc}"
        origin_coords = [await _coordinate_from_any(origin) for origin in origins]
        destination_coords = [await _coordinate_from_any(destination) for destination in destinations]
        coords = origin_coords + destination_coords
        locations = [[lng, lat] for lat, lng in coords]
        source_indexes = list(range(len(origin_coords)))
        destination_indexes = list(range(len(origin_coords), len(coords)))
        profile = _map_profile(arguments.get("mode"))
        data = await _post(
            f"{OPENROUTESERVICE_BASE_URL}/v2/matrix/{profile}",
            json_data={
                "locations": locations,
                "sources": source_indexes,
                "destinations": destination_indexes,
                "metrics": ["distance", "duration"],
                "units": "m",
            },
            headers=_ors_headers(),
        )
        distances = data.get("distances") or []
        durations = data.get("durations") or []
        rows = []
        for row_index, distance_row in enumerate(distances):
            elements = []
            for col_index, distance in enumerate(distance_row):
                duration = durations[row_index][col_index] if row_index < len(durations) and col_index < len(durations[row_index]) else None
                elements.append(
                    {
                        "status": "OK",
                        "distance": _google_distance_text(distance),
                        "duration": _google_duration_text(duration),
                    }
                )
            rows.append({"elements": elements})
        return json.dumps(
            {
                "status": "OK",
                "provider": "openrouteservice",
                "origin_addresses": [str(o) for o in origins],
                "destination_addresses": [str(d) for d in destinations],
                "rows": rows,
                "raw": data,
            },
            indent=2,
        )
    params: dict[str, Any] = {
        "origins": "|".join(str(o) for o in origins),
        "destinations": "|".join(str(d) for d in destinations),
        "key": GOOGLE_API_KEY,
    }
    mode = arguments.get("mode")
    if mode:
        params["mode"] = mode
    data = await _get(
        "https://maps.googleapis.com/maps/api/distancematrix/json",
        params=params,
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_directions
# ---------------------------------------------------------------------------

async def maps_directions(arguments: dict[str, Any]) -> str:
    origin = arguments.get("origin", "")
    destination = arguments.get("destination", "")
    if not origin or not destination:
        return "Error: 'origin' and 'destination' are required"
    if not GOOGLE_API_KEY:
        if not OPENROUTESERVICE_API_KEY:
            try:
                return json.dumps(
                    await _osrm_directions(origin, destination, mode=arguments.get("mode")),
                    indent=2,
                )
            except Exception as exc:
                return f"Error: maps_directions fallback failed: {exc}"
        origin_coord = await _coordinate_from_any(origin)
        destination_coord = await _coordinate_from_any(destination)
        profile = _map_profile(arguments.get("mode"))
        data = await _post(
            f"{OPENROUTESERVICE_BASE_URL}/v2/directions/{profile}/json",
            json_data={
                "coordinates": [
                    [origin_coord[1], origin_coord[0]],
                    [destination_coord[1], destination_coord[0]],
                ],
                "instructions": True,
            },
            headers=_ors_headers(),
        )
        routes_payload = []
        for route in data.get("routes", []):
            summary = route.get("summary") or {}
            steps = []
            for segment in route.get("segments", []):
                for step in segment.get("steps", []):
                    steps.append(
                        {
                            "instructions": step.get("instruction"),
                            "distance": _google_distance_text(step.get("distance")),
                            "duration": _google_duration_text(step.get("duration")),
                            "travel_mode": profile,
                        }
                    )
            routes_payload.append(
                {
                    "summary": profile,
                    "distance": _google_distance_text(summary.get("distance")),
                    "duration": _google_duration_text(summary.get("duration")),
                    "steps": steps,
                    "provider": "openrouteservice",
                }
            )
        return json.dumps({"status": "OK", "provider": "openrouteservice", "routes": routes_payload, "raw": data}, indent=2)
    params: dict[str, Any] = {
        "origin": origin,
        "destination": destination,
        "key": GOOGLE_API_KEY,
    }
    mode = arguments.get("mode")
    if mode:
        params["mode"] = mode
    data = await _get(
        "https://maps.googleapis.com/maps/api/directions/json",
        params=params,
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_search_places
# ---------------------------------------------------------------------------

async def maps_search_places(arguments: dict[str, Any]) -> str:
    query = arguments.get("query", "")
    if not query:
        return "Error: 'query' is required"
    if not GOOGLE_API_KEY:
        data = await _fallback_geocode(query)
        places = []
        for result in data.get("results", []):
            props = result.get("properties") or {}
            loc = result.get("geometry", {}).get("location")
            places.append(
                {
                    "name": props.get("name") or result.get("formatted_address"),
                    "formatted_address": result.get("formatted_address"),
                    "location": loc,
                    "place_id": result.get("place_id"),
                    "rating": None,
                    "user_ratings_total": None,
                    "types": props.get("layer") or props.get("type"),
                    "provider": result.get("provider"),
                }
            )
        return json.dumps({"status": data.get("status"), "provider": data.get("provider"), "places": places, "raw": data.get("raw")}, indent=2)
    params: dict[str, Any] = {"query": query, "key": GOOGLE_API_KEY}
    location = arguments.get("location")
    if location:
        params["location"] = location
    radius = arguments.get("radius")
    if radius:
        params["radius"] = radius
    data = await _get(
        "https://maps.googleapis.com/maps/api/place/textsearch/json",
        params=params,
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# maps_place_details
# ---------------------------------------------------------------------------

async def maps_place_details(arguments: dict[str, Any]) -> str:
    place_id = arguments.get("place_id", "")
    if not place_id:
        return "Error: 'place_id' is required"
    if not GOOGLE_API_KEY:
        data = await _fallback_geocode(place_id, limit=1)
        results = data.get("results") or []
        if not results:
            return json.dumps({"status": "ZERO_RESULTS", "provider": data.get("provider"), "result": None}, indent=2)
        result = results[0]
        return json.dumps(
            {
                "status": "OK",
                "provider": data.get("provider"),
                "result": {
                    "name": result.get("properties", {}).get("name") or result.get("formatted_address"),
                    "formatted_address": result.get("formatted_address"),
                    "location": result.get("geometry", {}).get("location"),
                    "place_id": result.get("place_id"),
                    "raw": result,
                },
            },
            indent=2,
        )
    data = await _get(
        "https://maps.googleapis.com/maps/api/place/details/json",
        params={"place_id": place_id, "key": GOOGLE_API_KEY},
    )
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# countries_population
# ---------------------------------------------------------------------------

async def countries_population(arguments: dict[str, Any]) -> str:
    country = arguments.get("country", "")
    if not country:
        return "Error: 'country' is required"
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(
            f"https://restcountries.com/v3.1/name/{country}",
            params={"fields": "name,population"},
        )
        resp.raise_for_status()
        data = resp.json()
    if isinstance(data, list) and data:
        return json.dumps({"country": data[0].get("name", {}).get("common", country),
                           "population": data[0].get("population")}, indent=2)
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# countries_area
# ---------------------------------------------------------------------------

async def countries_area(arguments: dict[str, Any]) -> str:
    country = arguments.get("country", "")
    if not country:
        return "Error: 'country' is required"
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(
            f"https://restcountries.com/v3.1/name/{country}",
            params={"fields": "name,area"},
        )
        resp.raise_for_status()
        data = resp.json()
    if isinstance(data, list) and data:
        return json.dumps({"country": data[0].get("name", {}).get("common", country),
                           "area_km2": data[0].get("area")}, indent=2)
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# weather_historical
# ---------------------------------------------------------------------------

async def weather_historical(arguments: dict[str, Any]) -> str:
    lat = arguments.get("latitude")
    lng = arguments.get("longitude")
    start_date = arguments.get("start_date") or arguments.get("date")
    end_date = arguments.get("end_date") or start_date
    if lat is None or lng is None or not start_date:
        return "Error: 'latitude', 'longitude', and 'start_date' (or 'date') are required"
    params = {
        "latitude": lat,
        "longitude": lng,
        "start_date": start_date,
        "end_date": end_date,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
    }
    data = await _get("https://archive-api.open-meteo.com/v1/archive", params=params)
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# weather_forecast
# ---------------------------------------------------------------------------

async def weather_forecast(arguments: dict[str, Any]) -> str:
    lat = arguments.get("latitude")
    lng = arguments.get("longitude")
    if lat is None or lng is None:
        return "Error: 'latitude' and 'longitude' are required"
    params = {
        "latitude": lat,
        "longitude": lng,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
    }
    data = await _get("https://api.open-meteo.com/v1/forecast", params=params)
    return json.dumps(data, indent=2)


# ---------------------------------------------------------------------------
# python_execute_code
# ---------------------------------------------------------------------------

async def python_execute_code(arguments: dict[str, Any]) -> str:
    code = arguments.get("code", "")
    if not code:
        return "Error: 'code' is required"
    timeout = arguments.get("timeout_seconds", 30)

    try:
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=float(timeout),
        )
        output = result.stdout
        if result.stderr:
            output += "\n" + result.stderr if output else result.stderr
        if result.returncode != 0:
            output = f"Exit code: {result.returncode}\n{output}"
        return output.strip() if output.strip() else "(no output)"
    except subprocess.TimeoutExpired:
        return f"Error: code execution timed out after {timeout}s"
    except Exception as e:
        return f"Error: {e}"


# ---------------------------------------------------------------------------
# Tool dispatcher
# ---------------------------------------------------------------------------

TOOLS: dict[str, Any] = {
    "fetch_webpage": fetch_webpage,
    "serper_search": serper_search,
    "maps_geocode": maps_geocode,
    "maps_reverse_geocode": maps_reverse_geocode,
    "maps_elevation": maps_elevation,
    "maps_distance_matrix": maps_distance_matrix,
    "maps_directions": maps_directions,
    "maps_search_places": maps_search_places,
    "maps_place_details": maps_place_details,
    "countries_population": countries_population,
    "countries_area": countries_area,
    "weather_historical": weather_historical,
    "weather_forecast": weather_forecast,
    "python_execute_code": python_execute_code,
}


async def dispatch(tool_name: str, arguments: dict[str, Any]) -> tuple[str, bool]:
    """Dispatch a tool call. Returns (result_text, success)."""
    fn = TOOLS.get(tool_name)
    if fn is None:
        return f"Error: unknown tool '{tool_name}'. Available: {', '.join(sorted(TOOLS))}", False
    try:
        result = await fn(arguments)
        # Tool functions return "Error: ..." for input validation failures
        success = not (
            result.startswith("Error: ") and len(result) < 200
        )
        return result, success
    except Exception as e:
        return f"Error executing {tool_name}: {e}", False
