# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Cultural_Palace_of_Nationalities

## Riddle

1. Seek the grand structure where cultures converge, built in the month when summer whispers began uniting traditions and creativity — which month and year graced its foundation?

2. A great thoroughfare in the heart of the capital, it runs through the city with how many distinct segments, connecting stories of the past to vibrant present?

3. If you ponder how far 2 of our earth's meters stretch into the vastness of the imperial system, how many feet would they become?

4. Reflecting on the number harvested in the previous clue, can you find the total of its unique prime factors?

5. A landmark known for its hospitality, this establishment claims how many meters in distance from the railway hub of the city?

6. To ascend to new heights, discover the elevation in meters that crowns this esteemed hotel.

7. Travelers describe their experiences here through ratings — what score do visitors bestow upon this cherished location?

8. Combine the height you've unearthed with the appreciation of travelers, then find the absolute difference in this formula: abs(elevation from clue 6 - rating from clue 7).

9. What transformation occurs when you take a mere meter and translate it into yards — how many of those yards will 1 meter yield?

10. Venture forth to a region known for its local governance — what height do the lands of this district rise to?

11. In reference to the height from clue 10, what is the sum of its distinct prime factors upon reflection?

12. To conclude this journey, combine your discoveries from clues 2, 4, and 5, and then compute (total from clue 2 + total from clue 4 + total from clue 5) % 10. What single digit emerges from this adventure?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Cultural_Palace_of_Nationalities` and extract `the month and year the Cultural Palace of Nationalities was built`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Chang%27an_Avenue` and extract `how many parts the Avenue consists of`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Beijing_Hotel` and extract `the distance from Beijing railway station`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"September 1959"`.
- Clue 2: canonical extracted value `2`.
- Clue 5: canonical extracted value `1.5`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 12: compute `(int_value(Clue 2) + int_value(Clue 4) + int_value(Clue 5)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Beijing Hotel"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "Beijing Hotel"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 10: use the local map tool chain `maps_geocode` args `{"address": "Townships of China"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
