# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Line_11_(Tianjin_Metro)

## Riddle

1. Seek the urban transit that spans across the bustling city of Tianjin; how many stations operate along this line, connecting its denizens to their destinations?

2. From the number you just uncovered, identify the next prime sentinel that stands in waiting.

3. A hub of journeys awaits at a certain railway nexus in Tianjin. In what year did this gateway to travel first welcome its passengers?

4. What is the height, in meters, of the ground beneath the major railway node you just explored?

5. Seek the approval rating travelers have for this transportation hub; what star rating do they bestow upon it?

6. Combine the altitude you found in clue 4 with the star rating from clue 5. What total emerges from this union?

7. Seek the article that discusses the tracks which allow most rapid urban transit to glide smoothly; what gauge do these trails commonly share?

8. Transform 21 meters into yards for an enlightening conversion; what figure do you arrive at?

9. After converting, can you find the next prime number which follows the value you have just derived?

10. In the text mentioning the narrow gauge tracks, there lies a value in centimeters at the header of the article; what is this measurement?

11. Just beyond this described location, there are hidden green spaces; how many parks can be found near the place known for its Niçard naming?

12. Now, compute the absolute difference between the values you've gathered: take the result from clue 2, subtract that from the one found in clue 10, and apply modulo 10 to your answer. What single digit emerges from this calculation?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Line_11_(Tianjin_Metro)` and extract `the number of stations in operation`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Tianjin_railway_station` and extract `the year Tianjin railway station was opened`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Rapid_transit_track_gauge` and extract `the track gauge used by the vast majority of rapid transit systems`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/3_ft_6_in_gauge_railways` and extract `the railway track gauge value shown in the article header (in centimetres)`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `21`.
- Clue 3: canonical extracted value `"1888"`.
- Clue 7: canonical extracted value `"1,435 mm (4 ft 8+1⁄2 in) standard gauge"`.
- Clue 10: canonical extracted value `106.7`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 12: compute `abs(int_value(Clue 2) - int_value(Clue 5)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 4: use the local map tool chain `maps_geocode` args `{"address": "Tianjin railway station"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 5: use the local map tool chain `maps_search_places` args `{"query": "Tianjin railway station"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 11: use the local map tool chain `maps_search_places` args `{"query": "parks near Niçard"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
