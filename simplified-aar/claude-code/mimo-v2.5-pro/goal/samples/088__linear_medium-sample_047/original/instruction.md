# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Oh_Caroline

## Riddle

Here is the riddle with the corrected clues:

1. Seek the page for a song famously associated with a name that suggests a friendly greeting and has a lyrical theme of longing; note the track's running time shown in the song's sidebar (the line that lists its duration); record that numeric value for clue 1.

2. How many decades did Mara Schwartz Kuge spend working in the Los Angeles music industry, as stated in the definition of the laid-back, nautical-themed soft-rock microgenre linked from the previous song's page? That count is clue 2.

3. If you next consult the encyclopedia article for the historic inland region of Fukushima Prefecture (the area famed for samurai clans and hot springs), what elevation above sea level in meters does that region report? Capture that height as clue 3.

4. The article that surveys music from the decade beginning in 1980 displays a set of language links at its top; how many different languages are shown there? Your answer becomes clue 4.

5. In a brief calculation: take the number you obtained in clue 4 and compute the sum of its distinct prime factors — that resulting number is clue 5 (hint: add together each distinct prime that divides the number from clue 4).

6. Adopt the voice of a sentimental critic and open the encyclopedia entry about songs written about romantic affection; how many language links appear at that article's header? Record that count as clue 6.

7. (One detour): on the page describing the historic district centered on Beech Street in Helena–West Helena, Arkansas, tally the stadiums that lie near the area roughly bounded by McDonough; the integer you count is clue 7.

8. Turn three meters into ordinary feet and report the whole-foot approximation (drop any fractional remainder); that whole-number count of feet is clue 8.

9. Next, take the integer you found in clue 8 and sum its decimal digits (add each digit together); the digit-sum you obtain is clue 9.

10. Finally, compute the digital root of the sum formed by adding clue 1, clue 5, clue 6, and clue 9 — in other words, evaluate digital_root(clue 1 + clue 5 + clue 6 + clue 9). The result will be a single digit between 0 and 9; that single digit is the treasure.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Oh_Caroline` and extract `the length listed in the infobox (field: 'Length')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Yacht_rock` and extract `the number of decades Mara Schwartz Kuge worked in the L.A. music industry`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/1980s_in_music` and extract `the number of languages listed at the top of the article`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Love_song` and extract `the number of languages listed at the top of the article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `3`.
- Clue 2: canonical extracted value `2`.
- Clue 4: canonical extracted value `5`.
- Clue 6: canonical extracted value `15`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 10: compute `digital_root(int_value(Clue 1) + int_value(Clue 5) + int_value(Clue 6) + int_value(Clue 9))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_geocode` args `{"address": "Aizu"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "stadiums near Roughly bounded by McDonough"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
