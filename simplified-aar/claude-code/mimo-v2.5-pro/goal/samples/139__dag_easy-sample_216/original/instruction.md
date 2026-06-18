# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Cap_binding_complex

## Riddle

1. Begin your journey in the microscopic realm where two strands intertwine, protected by an intricate cap. The model depicts a mighty bond — what hue colors its heavy chain?

2. Venture to a bustling city known for its stars and studios, nestled between ocean and hills. Ascend its elevated heights: how many meters above sea level is this entertainment capital?

3. Under skies of perpetual sunshine, measure once more the city's heights. Ascertain its altitude, tracing lines of latitude and longitude.

4. As fame and fortune dine beneath palm trees, consider the vast number of culinary delights that fill this city's air. How many dining establishments enhance its cultural flavor?

5. Combine the heights of this urban sprawl with the abundance of its eateries. Calculate the sum that marries elevation and culinary multiplicity (referring to clues 3 and 4).

6. Make your way to a movement driven by dreams of homeland tales. Within the narrative of years and uprisings, how many spans of ten years are covered in the section recounting policies and revolts during tumultuous times?

7. Cross the seas to where debates echo in chambers of the grandest order. Established long ago, what year marks the beginning of this venerable institution's political journey?

8. With wisdom gathered, resolve the equation that ties together your discoveries. Compute this arithmetic journey: take the absolute difference between clue 2’s towering measure and cliff-side flavors from clue 4, modulo 10. What single digit emerges, closing your quest from cap to kingdom?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Cap_binding_complex` and extract `the heavy chain color in the cap-binding complex surface model`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Los_Angeles,_California` and extract `the elevation listed in the infobox (field: 'Elevation')`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Zionism` and extract `the number of decades covered in the subsection titled 'Zionist policies and the 1936–1939 Arab Revolt'`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Parliament_of_the_United_Kingdom` and extract `the founding/establishment year in the infobox (field: 'Established')`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"pink"`.
- Clue 2: canonical extracted value `233`.
- Clue 6: canonical extracted value `"1"`.
- Clue 7: canonical extracted value `1`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 8: compute `abs(int_value(Clue 2) - int_value(Clue 4)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_geocode` args `{"address": "Los Angeles, California"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 4: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Los Angeles, California"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

## Available Tools

You have access to the following tools via the command-line tool at `/app/tools.py`. Run tools like this:

```bash
python3 /app/tools.py <tool_name> '<json_arguments>'
```

### Web Tools
- **fetch_webpage**: Fetch and convert a webpage to markdown. Args: `{"url": "https://..."}`
- **serper_search**: Search the web using Serper API. Args: `{"query": "search terms"}`

### Maps & Location Tools
For this converted benchmark, these map tools keep the official names but are backed by deterministic local open-map fixture data. When a clue asks for elevation, nearby place counts, place ratings, driving distance, driving duration, or map-coordinate weather, use these tools' returned values rather than substituting Wikipedia facts or general world knowledge.
- **maps_geocode**: Geocode an address to coordinates. Args: `{"address": "Mount Everest"}`
- **maps_reverse_geocode**: Reverse geocode coordinates. Args: `{"latitude": 27.98, "longitude": 86.92}`
- **maps_elevation**: Get elevation for coordinates. Args: `{"locations": [{"latitude": 27.98, "longitude": 86.92}]}`
- **maps_distance_matrix**: Compute distances between locations. Args: `{"origins": ["Place A"], "destinations": ["Place B"]}`
- **maps_directions**: Get directions between locations. Args: `{"origin": "Place A", "destination": "Place B"}`
- **maps_search_places**: Search for places near a location. Args: `{"query": "restaurants", "location": "New York"}`
- **maps_place_details**: Get details for a place. Args: `{"place_id": "ChIJ..."}`

### Data Tools
- **countries_population**: Get country population. Args: `{"country": "France"}`
- **countries_area**: Get country area. Args: `{"country": "France"}`
- **weather_historical**: Get historical weather. Args: `{"latitude": 48.85, "longitude": 2.35, "date": "2024-01-15"}`
- **weather_forecast**: Get weather forecast. Args: `{"latitude": 48.85, "longitude": 2.35}`

### Code Tools
- **python_execute_code**: Execute Python code and return the result. Args: `{"code": "print(2 + 2)"}`

## Instructions

1. Follow the riddle clues **in order**, starting from the seed URL.
2. Use `fetch_webpage` to read Wikipedia pages and extract information.
3. Use the appropriate tools (geocoding, elevation, distance, etc.) as the clues require.
4. Use `python_execute_code` for arithmetic or date computations.
5. Keep track of all extracted values — the final computation combines them.
6. The final answer is always a **single digit (0-9)**.

When you have determined the final answer, write it to `/app/answer.txt`:

```bash
echo -n "X" > /app/answer.txt
```

where X is the single digit (0-9).
