# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Nomantu_Nkomo-Ralehoko

## Riddle

Here is the corrected riddle:

1. There exists a page for a prominent South African politician known for her work in the provincial health sector; read its opening and record the date on which she assumed the provincial Health and Wellness portfolio.

2. Seek the provincial government's main page that is linked from that biography; within its description of the legislature, note how many members serve in the provincial assembly.

3. How many public parks lie in the vicinity of the building that houses the provincial assembly you just visited — count the parks near that seat of government.

4. If you take the park-count from clue 3 and write it using classical Roman numerals, how many characters long is that Roman numeral?

5. The article about the current Premier of Gauteng — the politician who took office in 2022 after serving as the province's education head and succeeding David Makhura — offers a simple conversion exercise: convert 73 degrees Celsius into the Fahrenheit-scale offset (that is, multiply by the standard 1.8 and discard any fractional part); which integer do you obtain?

6. The nation's central administration hides an elevation for its address; consult the national government's page and note the elevation above sea level reported there.

7. (A short brainteaser:) take the elevation from clue 6 and express it in binary, then count how many 1-bits appear in that binary representation.

8. In the narrative of upcoming elections, count the total days lying between 2022-10-07 and 2026-03-15 — how many days separate those two dates?

9. Finally, resolve this arithmetic using only the numeric results you obtained: compute the digital root of (clue 2 + clue 5 + clue 7 + clue 8). The outcome will be a single digit between 0 and 9 — that single digit is your final answer.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Nomantu_Nkomo-Ralehoko` and extract `date she assumed office as Gauteng MEC for Health and Wellness`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Government_of_Gauteng` and extract `the number of members of the Gauteng Provincial Legislature`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"7 October 2022"`.
- Clue 2: canonical extracted value `73`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 9: compute `digital_root(int_value(Clue 2) + int_value(Clue 5) + int_value(Clue 7) + int_value(Clue 8))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "parks near Gauteng Provincial Legislature"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Government of South Africa"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
