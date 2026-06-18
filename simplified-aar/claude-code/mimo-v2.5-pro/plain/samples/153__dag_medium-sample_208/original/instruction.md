# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Raging_Bull

## Riddle

1. Begin your journey rooted in cinema, where boxing gloves and raw determination collide in a story immortalized by a creator known for taxis and jazz. What nation claims production credit for this 1980 cinematic masterpiece?

2. From that land of stars and stripes, pause to ponder—how lofty a height does this country's land surface rest, on average, above the ocean's embrace?

3. Nearby, cultural halls abound. Count how many museums open their grand doors to curious minds across this expanse.

4. With those two numbers as your guiding stars, sum the altitude of the States to the number of these havens of history. What total do you uncover?

5. Seek out the reclusive maestro behind the lens, a virtuoso equally at home on screen and behind it. How often has he taken the vow of matrimony?

6. Take a detour into the realm of bits and bytes: convert that marriage tally to its binary equivalent. How many times does the digit of destiny, the "1," appear?

7. Consider the pages of time chronicling the highest honors of the silver screen. How many companies have relished more than one golden moment of recognition?

8. Picture an award night of splendor. Calculate the passage between two springtime marches, 1981 and 2026—how many days span that era?

9. Reduce that lapse of days down to its essence, summing digits into a single, stubbornly small whole. What digit remains?

10. Look now to an artist who tread the boards and faces off against the bull. How many golden statuettes has he claimed as his own conquest?

11. From a fellow of that bull's tale, how many years did he first bear the spotlight before his initial retreat?

12. The dawn of sports in cinema began with flickering snippets displayed for public view. What year marked this lively start?

13. A concluding moment where tales of arts and numbers converge: blend the accolades of art from clue 3, matrimonial commitments from clue 5, the concentrated essence of days from clue 9, and award triumphs from clue 10. Discover their combined digital root. What solitary digit does this amalgamation reveal?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Raging_Bull` and extract `the country listed in the infobox (field: 'Country')`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Martin_Scorsese` and extract `the number of marriages Martin Scorsese has had`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Academy_Award_for_Best_Picture` and extract `the number of production companies and distributors with multiple nominations and wins`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Robert_De_Niro` and extract `the number of Academy Awards won by Robert De Niro`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Joe_Pesci` and extract `the number of years Joe Pesci was initially active in his career`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Sports_film` and extract `the year unscripted matches were publicly shown as short reels`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"United States"`.
- Clue 5: canonical extracted value `"5"`.
- Clue 7: canonical extracted value `"19"`.
- Clue 10: canonical extracted value `"2"`.
- Clue 11: canonical extracted value `"38"`.
- Clue 12: canonical extracted value `1894`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 13: compute `digital_root(int_value(Clue 3) + int_value(Clue 5) + int_value(Clue 9) + int_value(Clue 10))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_geocode` args `{"address": "United States"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "museums near United States"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
