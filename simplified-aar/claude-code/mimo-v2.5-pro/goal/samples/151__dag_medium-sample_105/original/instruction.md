# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Waterfield_Library

## Riddle

1. Seek the abode of knowledge tucked within a university; uncover the precise coordinates of this learning haven.

2. With those coordinates in mind, how high does this scholarly refuge rise above sea level?

3. Explore the academic environment surrounding your first discovery. How many institutions of higher learning thrive in proximity to this library?

4. By combining the elevation you just determined with the number of nearby universities, what is the absolute difference when you subtract one from your elevation?

5. Journey to the educational center known for nurturing athletes; how many minutes would it take to drive from this campus to the library?

6. A many-islanded region dwells in the Pacific, its name resonates with tales of ancient beliefs. How many archipelagos does the sun-kissed landscape encompass in its description?

7. From the count you just unearthed, what is the largest prime factor that composes that number?

8. A language rich with history boasts a small community of native speakers. Can you find out how many voices contribute to this linguistic legacy?

9. From that figure, distill its essence into a single number by computing its digital root. What do you obtain?

10. There exists a page where soulful sounds meet their heritage — how many stylistic roots are celebrated within its descriptions?

11. Now, turn your attention back to that vibrant locale; how many eateries can you find nestled around the campus in question?

12. Finally, to conclude your scavenger's journey, compute the digital root of the sum of the elevation from clue 2, the number of nearby universities from clue 3, and the stylistic origins from clue 10. Remember, this answer is a single digit (0-9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Waterfield_Library` and extract `the coordinates of Waterfield Library as listed`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Melanesian_mythology` and extract `the number of archipelagos/island areas named in the opening paragraph as encompassed by Melanesia`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Judeo-Tat` and extract `the number of native speakers given in the infobox`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/British_soul` and extract `the number of stylistic origins listed in the infobox`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"36°36′49″N 88°19′17″W﻿ / ﻿36.6135°N 88.3215°W﻿ / 36.6135; -88.3215"`.
- Clue 6: canonical extracted value `6`.
- Clue 8: canonical extracted value `80000`.
- Clue 10: canonical extracted value `4`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 12: compute `digital_root(int_value(Clue 2) + int_value(Clue 3) + int_value(Clue 10))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_geocode` args `{"address": "Waterfield Library"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "universities near Waterfield Library"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 5: use the local map tool chain `maps_directions` args `{"destination": "Waterfield Library", "mode": "driving", "origin": "Murray State University"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 11: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Murray"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
