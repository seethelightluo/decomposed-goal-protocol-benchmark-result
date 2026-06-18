# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/SS_Benjamin_Noble

## Riddle

1. Seek the wooden vessel that once shuttled supplies on the Great Lakes — where did her journey begin?

2. From the old shipyard, chart a course to a waterfront marked by industry; what distance lies between this landmark and the great lake near Knife River?

3. In your travels, consider the number you uncovered and unveil the sum of its distinct prime factors.

4. As you gaze upon the riverside where life flourishes, how long would it take to reach the shores of Knife River from this bustling hub?

5. The journey's time reveals a secret — distill this duration to its essence, uncover the digital root of your latest find.

6. Roam further north, near the city known for its art and sports; how many stadiums dot the landscape around this urban area?

7. At the riverside marina, water's edge calls to you; discover the height above sea level where tranquility meets the tide.

8. Seek the page that chronicles a local titan of shipbuilding; within its lines, the years of its establishment lie waiting — what are they?

9. Now, to conclude your quest, compute the absolute difference of clues 2 and 3, taking the result of that operation and applying modulo 10 — what single digit does it bestow upon you?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/SS_Benjamin_Noble` and extract `the location listed in the infobox (field: 'Location')`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Detroit_Shipbuilding_Company` and extract `the years listed as the complex's built dates`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"Lake Superior near Knife River"`.
- Clue 8: canonical extracted value `"1892, 1902, c. 1910s"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 9: compute `abs(int_value(Clue 2) - int_value(Clue 3)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_geocode` args `{"address": "1801–1803 and 1900 Atwater St."}` -> `coords_a`; then `maps_geocode` args `{"address": "Lake Superior near Knife River"}` -> `coords_b`; then `maps_distance_matrix` args `{"__from_previous_as_origins_destinations": ["coords_a", "coords_b"]}` -> `distance_km`. Use the final `distance_km` value as this clue's number.
- Clue 4: use the local map tool chain `maps_directions` args `{"destination": "Lake Superior near Knife River", "mode": "driving", "origin": "Detroit International Riverfront"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 6: use the local map tool chain `maps_search_places` args `{"query": "stadiums near Buffalo"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 7: use the local map tool chain `maps_geocode` args `{"address": "Riverside Marina"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
