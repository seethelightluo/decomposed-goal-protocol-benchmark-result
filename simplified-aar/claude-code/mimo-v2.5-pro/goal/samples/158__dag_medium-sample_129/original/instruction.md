# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Netflix

## Riddle

1. Seek the streaming giant that began its journey as a mail-order rental service in the year when the world first embraced the internet for leisure — what year was that?

2. What video service, birthed by a fierce competitor known for online shopping, has sported the same logo since a year in the early 2010s?

3. A certain streaming platform hails from a tech leader known for its sleek devices. Discover how many languages this article is translated into — what number do you find?

4. From the answer to clue 3, unveil its digital root; this sums the digits of your answer until a single digit remains.

5. There exists a legacy studio famous for its roaring lion. Dig deep to find out in which year this cinematic institution was established.

6. How many days separate the promising debut of a certain retail house in 1985 from its ultimate closure in 2026?

7. What number emerges when you take the result from clue 6 and reverse its digits? 

8. Journey to the town where the streaming titans find their roots. How many languages can you discover listed in that article?

9. Seek the height above sea level of that very town — what figure do you uncover?

10. Count the nearby stadiums that surround this charming locale — how many can you find?

11. Take the elevation from clue 9 and combine it with the stadium count from clue 10 by calculating the absolute difference (110 - 20). 

12. Now, revisit the altitude of this bustling town — what is its elevation again?

13. Compute the final value by finding the absolute difference between the results of clue 3 and clue 6, then taking the result modulo 10: abs(clue 3 - clue 6) % 10. 

This last computation should yield your final answer, a single digit ranging from 0 to 9.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Netflix` and extract `start year of the 'Launch as a mail-based rental business (1997–2006)' subsection`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Amazon_Prime_Video` and extract `the year Prime Video's logo has been used since (infobox caption)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Apple_TV_(streaming_service)` and extract `the number of languages the article is available in (as shown near top)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Metro-Goldwyn-Mayer` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Los_Gatos,_California` and extract `the number of languages listed for this article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1997`.
- Clue 2: canonical extracted value `"2024"`.
- Clue 3: canonical extracted value `41`.
- Clue 5: canonical extracted value `17`.
- Clue 8: canonical extracted value `56`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 13: compute `abs(int_value(Clue 3) - int_value(Clue 6)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 9: use the local map tool chain `maps_geocode` args `{"address": "Los Gatos, California"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 10: use the local map tool chain `maps_search_places` args `{"query": "stadiums near Los Gatos, California"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 12: use the local map tool chain `maps_geocode` args `{"address": "Los Gatos, California"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
