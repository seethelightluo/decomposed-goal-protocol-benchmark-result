#!/usr/bin/env python3
"""Deterministic local map backend with Google/AAR-compatible output shapes."""

from __future__ import annotations

import hashlib
import json
import math
import re
from datetime import date
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
DEFAULT_DATA = ROOT / "local_osm_fixture.json"

POI_ALIASES = {
    "museum": "museums",
    "museums": "museums",
    "restaurant": "restaurants",
    "restaurants": "restaurants",
    "park": "parks",
    "parks": "parks",
    "hotel": "hotels",
    "hotels": "hotels",
    "hospital": "hospitals",
    "hospitals": "hospitals",
    "university": "universities",
    "universities": "universities",
    "library": "libraries",
    "libraries": "libraries",
    "stadium": "stadiums",
    "stadiums": "stadiums",
    "temple": "temples",
    "temples": "temples",
    "church": "churches",
    "churches": "churches",
    "historic": "historic",
    "attraction": "attractions",
    "attractions": "attractions",
}


def load_fixture(path: Path | None = None) -> dict[str, Any]:
    return json.loads(Path(path or DEFAULT_DATA).read_text(encoding="utf-8"))


def stable_int(value: Any) -> int:
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return int(hashlib.sha256(raw).hexdigest()[:16], 16)


def _clean_coord_text(value: Any) -> str:
    text = str(value)
    for old, new in {
        "\ufeff": " ",
        "\u200b": " ",
        "′": "'",
        "’": "'",
        "″": '"',
        "“": '"',
        "”": '"',
    }.items():
        text = text.replace(old, new)
    return re.sub(r"\s+", " ", text).strip()


def _canonical_place_text(value: Any) -> str:
    text = _clean_coord_text(value)
    text = re.sub(r"\[\[[^\]]+\]\]\(#cite_note-[^)]+\)", "", text)
    text = re.sub(r"\[[^\]]*\]\(#cite_note-[^)]+\)", "", text)
    text = re.sub(r"\[(.*?)\]\([^)]+\)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def slug(value: Any) -> str:
    return re.sub(r"[^a-z0-9]+", " ", _canonical_place_text(value).lower()).strip()


def _valid_lat_lon(lat: float, lon: float) -> bool:
    return -90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0


def _dms_to_decimal(degrees: str, minutes: str, seconds: str, hemisphere: str) -> float:
    value = float(degrees) + float(minutes) / 60.0 + float(seconds) / 3600.0
    return -value if hemisphere.upper() in {"S", "W"} else value


def _coords_from_text(value: Any) -> tuple[float, float] | None:
    text = _clean_coord_text(value)

    # Prefer explicit decimal pairs from strings such as
    # "42.3562306; -83.0637944&params=..." because they are already normalized.
    match = re.search(r"([-+]?\d{1,3}(?:\.\d+)?)\s*;\s*([-+]?\d{1,3}(?:\.\d+)?)", text)
    if match:
        lat = float(match.group(1))
        lon = float(match.group(2))
        if _valid_lat_lon(lat, lon):
            return lat, lon

    match = re.search(r"([-+]?\d{1,3}\.\d+)\s*,\s*([-+]?\d{1,3}\.\d+)", text)
    if match:
        lat = float(match.group(1))
        lon = float(match.group(2))
        if _valid_lat_lon(lat, lon):
            return lat, lon

    match = re.search(
        r"([-+]?\d{1,3}(?:\.\d+)?)\s*°?\s*([NS])\b.*?"
        r"([-+]?\d{1,3}(?:\.\d+)?)\s*°?\s*([EW])\b",
        text,
        flags=re.IGNORECASE,
    )
    if match:
        lat = float(match.group(1))
        lon = float(match.group(3))
        if match.group(2).upper() == "S":
            lat = -lat
        if match.group(4).upper() == "W":
            lon = -lon
        if _valid_lat_lon(lat, lon):
            return lat, lon

    match = re.search(
        r"(\d{1,3})\s*°\s*(\d{1,2})\s*'\s*(\d+(?:\.\d+)?)\s*\"?\s*([NS])\b.*?"
        r"(\d{1,3})\s*°\s*(\d{1,2})\s*'\s*(\d+(?:\.\d+)?)\s*\"?\s*([EW])\b",
        text,
        flags=re.IGNORECASE,
    )
    if match:
        lat = _dms_to_decimal(match.group(1), match.group(2), match.group(3), match.group(4))
        lon = _dms_to_decimal(match.group(5), match.group(6), match.group(7), match.group(8))
        if _valid_lat_lon(lat, lon):
            return lat, lon

    return None


def _locations(data: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    return sorted(data["locations"].items())


def _coord_elevation_m(lat: float, lon: float) -> int:
    raw = stable_int({"lat": round(lat, 5), "lon": round(lon, 5), "kind": "elevation"})
    return int(raw % 1800) - 80


def _virtual_location_from_text(text: Any) -> tuple[str, dict[str, Any]]:
    canonical_text = _canonical_place_text(text) or "unnamed place"
    text_slug = slug(canonical_text) or "unnamed"
    raw = stable_int({"place": text_slug, "kind": "virtual_location"})
    # Keep the virtual map in a broad Europe/Mediterranean bounding box so
    # route durations stay realistic while still giving many distinct points.
    lat = 35.0 + ((raw >> 8) % 180_000) / 10_000.0
    lon = -10.0 + ((raw >> 28) % 360_000) / 10_000.0
    loc = {
        "name": f"Local fixture point for {canonical_text}",
        "aliases": [str(text), canonical_text],
        "lat": round(lat, 5),
        "lon": round(lon, 5),
        "elevation_m": _coord_elevation_m(lat, lon),
        "road_speed_kmh": 35 + raw % 35,
        "virtual": True,
    }
    return f"virtual-{raw % 10_000_000:07d}", loc


def _virtual_location_from_coords(latitude: Any, longitude: Any) -> tuple[str, dict[str, Any]]:
    lat = round(float(latitude), 5)
    lon = round(float(longitude), 5)
    raw = stable_int({"lat": lat, "lon": lon, "kind": "coord_location"})
    loc = {
        "name": f"Local fixture point {lat:.5f},{lon:.5f}",
        "aliases": [],
        "lat": lat,
        "lon": lon,
        "elevation_m": _coord_elevation_m(lat, lon),
        "road_speed_kmh": 35 + raw % 35,
        "virtual": True,
    }
    return f"coord-{raw % 10_000_000:07d}", loc


def location_for_text(data: dict[str, Any], text: Any) -> tuple[str, dict[str, Any]]:
    coords = _coords_from_text(text)
    if coords is not None:
        return location_for_coords(data, coords[0], coords[1])
    text_slug = slug(text)
    for key, loc in _locations(data):
        names = [key, loc.get("name", ""), *loc.get("aliases", [])]
        if text_slug in {slug(item) for item in names}:
            return key, loc
    return _virtual_location_from_text(text)


def _haversine_km(a: dict[str, Any], b: dict[str, Any]) -> float:
    radius_km = 6371.0088
    lat1 = math.radians(float(a["lat"]))
    lon1 = math.radians(float(a["lon"]))
    lat2 = math.radians(float(b["lat"]))
    lon2 = math.radians(float(b["lon"]))
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * radius_km * math.asin(math.sqrt(h))


def location_for_coords(data: dict[str, Any], latitude: Any, longitude: Any) -> tuple[str, dict[str, Any]]:
    probe = {"lat": float(latitude), "lon": float(longitude)}
    nearest = min(_locations(data), key=lambda item: _haversine_km(probe, item[1]))
    if _haversine_km(probe, nearest[1]) < 0.02:
        return nearest
    return _virtual_location_from_coords(latitude, longitude)


def _latlng(loc: dict[str, Any]) -> dict[str, float]:
    return {"lat": float(loc["lat"]), "lng": float(loc["lon"])}


def _latlon(loc: dict[str, Any]) -> dict[str, float]:
    return {"latitude": float(loc["lat"]), "longitude": float(loc["lon"])}


def geocode(data: dict[str, Any], address: Any) -> dict[str, Any]:
    key, loc = location_for_text(data, address)
    result = {
        "formatted_address": f"{address} [local fixture: {loc['name']}]",
        "place_id": f"openmap:{key}:{stable_int(address) % 1_000_000}",
        "geometry": {"location": _latlng(loc)},
        "types": ["local_fixture", "geocode"],
    }
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "query": str(address),
        "location": _latlng(loc),
        "results": [result],
    }


def reverse_geocode(data: dict[str, Any], latitude: Any, longitude: Any) -> dict[str, Any]:
    key, loc = location_for_coords(data, latitude, longitude)
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "results": [
            {
                "formatted_address": loc["name"],
                "place_id": f"openmap:{key}",
                "geometry": {"location": _latlng(loc)},
                "types": ["local_fixture", "reverse_geocode"],
            }
        ],
    }


def _category_from_query(query: Any) -> str:
    query_slug = slug(query)
    for token, canonical in POI_ALIASES.items():
        if re.search(rf"\b{re.escape(token)}\b", query_slug):
            return canonical
    return "places"


def _near_text_from_query(query: Any) -> str:
    text = str(query)
    match = re.search(r"\bnear\s+(.+)$", text, flags=re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text


def search_places(data: dict[str, Any], query: Any, *, location: Any = None, radius: Any = None) -> dict[str, Any]:
    category = _category_from_query(query)
    loc_text = location if location not in (None, "") else _near_text_from_query(query)
    canonical_loc_text = _canonical_place_text(loc_text)
    coords = _coords_from_text(canonical_loc_text)
    if coords is not None:
        key, loc = location_for_coords(data, coords[0], coords[1])
        location_key = f"{float(loc['lat']):.5f},{float(loc['lon']):.5f}"
    else:
        key, loc = location_for_text(data, canonical_loc_text)
        location_key = slug(canonical_loc_text)
    base = stable_int({"category": category, "location": location_key, "radius": radius, "key": key})
    count = base % 5 + 1
    places = []
    for idx in range(count):
        rating_tenths = 20 + stable_int([query, key, idx, "rating"]) % 30
        offset = (idx + 1) * 0.001
        places.append(
            {
                "name": f"{category.title()} Fixture {idx + 1} near {loc['name']}",
                "formatted_address": f"{loc['name']} local fixture zone {idx + 1}",
                "place_id": f"openmap:{key}:{category}:{idx + 1}",
                "rating": round(rating_tenths / 10.0, 1),
                "types": [category, "local_fixture"],
                "location": {"latitude": float(loc["lat"]) + offset, "longitude": float(loc["lon"]) - offset},
                "geometry": {"location": {"lat": float(loc["lat"]) + offset, "lng": float(loc["lon"]) - offset}},
            }
        )
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "query": str(query),
        "category": category,
        "location": loc["name"],
        "radius": radius,
        "places": places,
    }


def place_details(data: dict[str, Any], place_id: Any) -> dict[str, Any]:
    key = str(place_id).split(":")[1] if str(place_id).startswith("openmap:") else None
    if key in data["locations"]:
        loc = data["locations"][key]
    else:
        _, loc = location_for_text(data, place_id)
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "result": {
            "name": loc["name"],
            "formatted_address": loc["name"],
            "geometry": {"location": _latlng(loc)},
            "rating": round((20 + stable_int(place_id) % 30) / 10.0, 1),
        },
    }


def _coords_from_any(data: dict[str, Any], value: Any) -> tuple[str, dict[str, Any]]:
    if isinstance(value, dict):
        lat = value.get("latitude", value.get("lat"))
        lng = value.get("longitude", value.get("lng", value.get("lon")))
        if lat is not None and lng is not None:
            return location_for_coords(data, lat, lng)
    return location_for_text(data, value)


def elevation(data: dict[str, Any], locations: list[dict[str, Any]]) -> dict[str, Any]:
    results = []
    for item in locations:
        key, loc = _coords_from_any(data, item)
        results.append(
            {
                "elevation": float(loc["elevation_m"]),
                "location": _latlng(loc),
                "resolution": 1,
                "place_id": f"openmap:{key}",
            }
        )
    return {"status": "OK", "provider": "openmap_local_fixture", "results": results}


def route(data: dict[str, Any], origin: Any, destination: Any, mode: Any = "driving") -> dict[str, Any]:
    _, a = _coords_from_any(data, origin)
    _, b = _coords_from_any(data, destination)
    factor = float(data["road"]["default_factor"])
    route_km = _haversine_km(a, b) * factor
    speeds = data["road"]["mode_speeds_kmh"]
    speed = float(speeds.get(str(mode or "driving"), speeds["driving"]))
    seconds = int(round(route_km / speed * 3600))
    meters = int(round(route_km * 1000))
    return {
        "distance_m": meters,
        "distance_km": route_km,
        "duration_s": seconds,
        "duration_min": seconds / 60.0,
        "origin": a["name"],
        "destination": b["name"],
        "mode": str(mode or "driving"),
    }


def distance_matrix(data: dict[str, Any], origins: list[Any], destinations: list[Any], mode: Any = "driving") -> dict[str, Any]:
    rows = []
    for origin in origins:
        elements = []
        for destination in destinations:
            r = route(data, origin, destination, mode)
            elements.append(
                {
                    "status": "OK",
                    "distance": {"value": r["distance_m"], "text": f"{r['distance_km']:.1f} km"},
                    "duration": {
                        "value": r["duration_s"],
                        "text": f"{int(float(r['duration_s']) / 60)} mins",
                        "minutes_floor": int(float(r["duration_s"]) / 60),
                    },
                }
            )
        rows.append({"elements": elements})
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "origin_addresses": [str(item) for item in origins],
        "destination_addresses": [str(item) for item in destinations],
        "rows": rows,
        "results": rows,
    }


def directions(data: dict[str, Any], origin: Any, destination: Any, mode: Any = "driving") -> dict[str, Any]:
    r = route(data, origin, destination, mode)
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "routes": [
            {
                "summary": f"Local fixture route from {r['origin']} to {r['destination']}",
                "distance": {"value": r["distance_m"], "text": f"{r['distance_km']:.1f} km"},
                "duration": {
                    "value": r["duration_s"],
                    "text": f"{int(float(r['duration_s']) / 60)} mins",
                    "minutes_floor": int(float(r["duration_s"]) / 60),
                },
                "legs": [],
                "steps": [],
            }
        ],
    }


def weather_historical(data: dict[str, Any], arguments: dict[str, Any]) -> dict[str, Any]:
    lat = arguments.get("latitude", 0)
    lng = arguments.get("longitude", 0)
    day_text = arguments.get("start_date") or arguments.get("date") or arguments.get("end_date") or "2024-06-15"
    try:
        ordinal = date.fromisoformat(str(day_text)).toordinal()
    except ValueError:
        ordinal = stable_int(day_text) % 100_000
    key, loc = location_for_coords(data, lat, lng)
    base = stable_int({"date": day_text, "loc": key, "lat": lat, "lng": lng})
    temperature = round(5 + (base % 280) / 10.0, 1)
    precipitation = round((base % 70) / 10.0, 1)
    snowfall = round((base % 15) / 10.0, 1)
    sunshine = int(12_000 + (base % 24_000) + ordinal % 600)
    return {
        "status": "OK",
        "provider": "openmap_local_fixture",
        "latitude": float(loc["lat"]),
        "longitude": float(loc["lon"]),
        "daily": {
            "time": [str(day_text)],
            "temperature_2m_max": [temperature],
            "precipitation_sum": [precipitation],
            "snowfall_sum": [snowfall],
            "sunshine_duration": [sunshine],
        },
        "temperature_2m_max": temperature,
        "daily.precipitation_sum[0]": precipitation,
        "daily.snowfall_sum[0]": snowfall,
        "daily.sunshine_duration[0]": sunshine,
    }


def catalog(data: dict[str, Any]) -> dict[str, Any]:
    return {
        "provider": "openmap_local_fixture",
        "locations": [loc["name"] for _, loc in _locations(data)],
        "poi_categories": sorted(set(POI_ALIASES.values())),
        "note": "Known fixture places use the listed points; every other place string deterministically generates a distinct local virtual point.",
    }


def extract_value(output: dict[str, Any], tool_name: str, output_key: str) -> Any:
    if tool_name == "maps_geocode":
        loc = output.get("location") or output.get("results", [{}])[0].get("geometry", {}).get("location", {})
        lat = loc.get("lat", loc.get("latitude"))
        lng = loc.get("lng", loc.get("longitude"))
        return {"latitude": str(lat), "longitude": str(lng)}
    if tool_name == "maps_elevation":
        return float(output["results"][0]["elevation"])
    if tool_name == "maps_search_places":
        if output_key == "place_rating":
            return float(output["places"][0]["rating"]) if output.get("places") else 0.0
        return len(output.get("places", []))
    if tool_name == "maps_distance_matrix":
        row = (output.get("results") or output.get("rows") or [{}])[0]
        elem = row.get("elements", [{}])[0]
        return float(elem["distance"]["value"]) / 1000.0
    if tool_name == "maps_directions":
        return int(float(output["routes"][0]["duration"]["value"]) / 60)
    if tool_name == "weather_historical":
        for key in ("daily.precipitation_sum[0]", "daily.snowfall_sum[0]", "daily.sunshine_duration[0]"):
            if key in output:
                return float(output[key])
        return float(output.get("temperature_2m_max", 0))
    return output
