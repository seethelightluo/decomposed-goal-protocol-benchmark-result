# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/St_Anne's_Church,_Woodplumpton

## Riddle

1. There lies a sacred spire in Woodplumpton, where a society devoted to sacred structures once undertook restoration. What contribution did they make around the turn of the 20th century?

2. Ascend your exploration to the heights of this church’s foundation. What does the ground below stand at, measured in meters?

3. Museums echo the past nearby — how many stand in the shadow of this historic sanctuary?

4. From your findings, discover the absolute difference between the elevation noted in clue 2 and the count of museums explored in clue 3. What is the value of this difference?

5. Within the congregation's embrace, there exists a wealth of organization. How many subdivisions are found in the section detailing union and dissolution of parishes?

6. The influence of community reverberates through ratings. Seek out the opinions on this parish's reputation — what score do visitors give it?

7. This holy ritual, celebrated weekly, unites believers. In how many tongues is the sacred liturgy offered?

8. From your earlier tasks, compute the absolute difference: take clue 1 and subtract clue 2. After finding the difference, apply modulo 10 to this result. What remains, a single digit for you to unveil?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/St_Anne%27s_Church,_Woodplumpton` and extract `the contribution made by the Manchester Church Building and Endowment Society towards the 1899–1900 restoration`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Parish_(Catholic_Church)` and extract `the number of subsections listed under 'Merger and suppression' in the table of contents`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Mass_(liturgy)` and extract `the number of languages shown in the article header`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `160`.
- Clue 5: canonical extracted value `1`.
- Clue 7: canonical extracted value `3`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 8: compute `abs(int_value(Clue 1) - int_value(Clue 2)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_geocode` args `{"address": "St Anne's Church, Woodplumpton"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "museums near St Anne's Church, Woodplumpton"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 6: use the local map tool chain `maps_search_places` args `{"query": "Parish"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.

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
