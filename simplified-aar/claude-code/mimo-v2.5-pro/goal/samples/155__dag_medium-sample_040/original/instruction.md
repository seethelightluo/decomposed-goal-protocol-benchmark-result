# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Floyd_E._Wagner

## Riddle

1. Unearth the life of a notable legislator who passed in his nineties. What was the age he left this world? 

2. For a measurement of space, convert 85 meters into the more familiar yards to guide your next search.

3. What significant year birthed a grand structure overseeing the legislative heart of the state? Seek it in the architectural history.

4. To see the city from below, uncover how high this storied building rises above sea level.

5. In your exploration of culinary delights, how many dining establishments lie within a stone's throw of the legislative heartland?

6. Absorb your findings: take the elevation you unearthed in clue 4 and subtract the number of nearby eateries from clue 5. What remains speaks to another facet of the landscape.

7. If you chart a course from the lawmaking body to where laws are debated, how many minutes would you find yourself traveling?

8. From your travel duration in clue 7, what is the sum of its individual prime factors? A number from the depths of mathematics awaits you.

9. Seek the origins of a party that has influenced governance here; when was this faction formed?

10. Travel through distance once more and convert 85 kilometers into miles for another measurement of land.

11. Upon your mileage discovery in clue 10, identify the largest prime factor hiding in plain sight.

12. Timelines stretch far—what year saw the drafting of the governing document that shaped statehood in the 20th century?

13. Finally, compute the value of (clue 3 + clue 4 + clue 6 + clue 7) modulo 10 to uncover a final digit on your quest. What single number emerges from your calculations?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Floyd_E._Wagner` and extract `age at death (in years)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Michigan_State_Capitol` and extract `the year of the Michigan State Capitol groundbreaking`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Michigan_Republican_Party` and extract `date the Michigan Republican Party was founded`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Constitution_of_Michigan` and extract `the created date of the Constitution of the State of Michigan of 1963 (infobox)`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `85`.
- Clue 3: canonical extracted value `"1872"`.
- Clue 9: canonical extracted value `"July 6, 1854"`.
- Clue 12: canonical extracted value `"August 1, 1962"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 13: compute `(int_value(Clue 3) + int_value(Clue 4) + int_value(Clue 6) + int_value(Clue 7)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 4: use the local map tool chain `maps_geocode` args `{"address": "Michigan State Capitol"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 5: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Michigan State Capitol"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 7: use the local map tool chain `maps_directions` args `{"destination": "Michigan State Capitol", "mode": "driving", "origin": "Michigan Legislature"}` -> `duration`. Use the final `duration` value as this clue's number.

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
