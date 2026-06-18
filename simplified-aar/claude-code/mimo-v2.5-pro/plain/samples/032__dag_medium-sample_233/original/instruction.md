# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Jordan_Kahu

## Riddle

Here is the riddle:

1. Begin your quest with the page on a rugby league player known for his international representation of a country famous for its indigenous culture and rugby prowess, whose first name is Jordan and last name rhymes with "Bahu." From his infobox, determine how tall this athlete stands (in number form, of course).

2. Once you've unlocked that figure, breathe life into it by discerning the sum of every unique prime number that forms it.

3. Shift your gaze to the vibrant capital of Queensland and its surroundings, and consult the stars—or rather, Google Maps—to uncover the current number of stars gracing Brisbane.

4. Direct your attention towards the valiant team representing the nation often referred to as the "Land of the Long White Cloud" in rugby league. In particular, recount the number of times the player named Ruben Wiki donned the national jersey.

5. Journey now to a southern city perched at the coordinates 41°18′S 174°47′E. Climb figuratively to where Wellington's altitude sits, tallied in meters, above the ocean's embrace.

6. Imagine you’re about to scale further heights with the number you’ve just gleaned, but pause briefly. Search for the next individual (prime number) that steps up from this height.

7. Your exploration veers towards the indigenous heart of a country known for its fierce haka dance. In the annals of their storied past, how many distinct chapters are penned within their 'History'?

8. Now, steer back across the sea to the cornerstone of Australia’s rugby league community. From their founding year, penned boldly at the top, extract the year that marked the beginning of their runs and victories.

9. Pause to reflect: gather strength from clues 6 and 7. Decode their secret by seeking the root of their sum—and therein lies the single digit you seek to crown your quest.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Jordan_Kahu` and extract `the height listed in the infobox (field: 'Height')`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/New_Zealand_national_rugby_league_team` and extract `the total number of caps held by Ruben Wiki for the New Zealand national rugby league team`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/M%C4%81ori_people` and extract `the number of subsections under the History section`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Brisbane_Broncos` and extract `the founding/establishment year in the infobox (field: 'Founded')`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `184`.
- Clue 4: canonical extracted value `55`.
- Clue 7: canonical extracted value `5`.
- Clue 8: canonical extracted value `1988`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 9: compute `digital_root(int_value(Clue 6) + int_value(Clue 7))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "Brisbane"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 5: use the local map tool chain `maps_geocode` args `{"address": "Wellington 41°18′S 174°47′E﻿ / ﻿41.300°S 174.783°E﻿ / -41.300; 174.783"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
