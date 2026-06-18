# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Tallinn_Marathon

## Riddle

1. Begin your quest at the Tallinn Marathon's starting line — a race weaving through Estonia's heart since 2010. Delve into its origin story: in which year did this annual event first grace the streets?

2. Ahead lies the legendary footrace commemorating a heroic fable from ancient Greece. What is the section number where this dramatic event's precise measurement is detailed?

3. Writing the distance you discovered as a numeral from ancient Rome, how many figures does this representation contain?

4. Imagine a network of stars guiding travelers from the sky. In this celestial array, how many bright beacons keep things orderly?

5. The measurement that threads through maps and guides north-south voyages is your next waypoint. How many tongues whisper its secrets across lands far and wide?

6. Chart a course to the erstwhile kingdom of northern might and discover where it housed its governing helm. What name adorned this capital during its zenith?

7. Stand on the ground where this capital rests and lift your gaze high. In meters, how elevated is this storied city above the vast expanse of the sea?

8. Within this historic capital, seek out the places of healing. Count how many such sanctuaries minister to the health of its denizens.

9. Combine the heights you reached in clue 7 with the places of healing you counted in clue 8. What sum crowns your efforts?

10. Return to that capital city you unearthed and admire its name once more. Not in the letters, but how many vowels sing within that storied moniker?

11. Venture into the jungle roads of an ancient Mesoamerican culture. Amidst the blueprints for their grand stone edifices, how many subdivisions unfold in the story of their architectural prowess?

12. The science of measuring our world's grand curves and subtle shifts awaits. In how many tongues is the tale of this geoscience sung?

13. To unlock the riddle's secret, combine your tales from clues 3, 11, and 12 into a single expression. Compute the absolute difference of 2 and 5, then let it dance amongst 10 — the remainder holds your final answer, a singular digit awaits.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Tallinn_Marathon` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Marathon` and extract `the section number for Distance`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Global_Positioning_System` and extract `the number of satellites in the full GPS constellation`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Latitude` and extract `the number of languages in which the article is available`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Swedish_Empire` and extract `the capital listed in the infobox (field: 'Capital')`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Maya_civilization` and extract `the number of subsections under the Architecture section`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Geodesy` and extract `the total number of languages in which the Geodesy article is available`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `2010`.
- Clue 2: canonical extracted value `"2"`.
- Clue 4: canonical extracted value `"24"`.
- Clue 5: canonical extracted value `128`.
- Clue 6: canonical extracted value `"Stockholm"`.
- Clue 11: canonical extracted value `"5"`.
- Clue 12: canonical extracted value `87`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 13: compute `abs(int_value(Clue 3) - int_value(Clue 11)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 7: use the local map tool chain `maps_geocode` args `{"address": "Stockholm"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 8: use the local map tool chain `maps_search_places` args `{"query": "hospitals near Stockholm"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
