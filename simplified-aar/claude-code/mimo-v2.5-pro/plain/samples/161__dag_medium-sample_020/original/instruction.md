# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Santiago_a_Mil_International_Theater_Festival

## Riddle

1. Track down the vibrant celebration of performance that transforms the streets of a Chilean capital into a theater stage. Where does this festival take place? 

2. What is the altitude of this bustling urban area, measured above sea level in meters?

3. In what number can you quantify the green sanctuaries that lie nearby, inviting both locals and visitors to enjoy nature's embrace?

4. If you subtract the total parks from the elevation you discovered, what is the absolute difference?

5. Explore again and determine the same count of parks that bring the pulse of nature to the city’s core. 

6. In another natural feat, search for the elevation recorded across the entirety of the nation that cradles your previous location in its heart.

7. Convert the elevation you just uncovered into a Roman numeral. What is the count of letters in this regal representation?

8. A neighborhood in Vancouver is known as a historical gem; what coordinates mark its vibrant streets where art and culture flourish?

9. Which public space in Glasgow finds itself at the heart of the city? You can find the grid references that pinpoint its location in the information provided. 

10. Along the bustling theatre district of London, how many patrons can fit into a renowned venue where the intimate atmosphere brings performances to life?

11. Calculate the next prime number that follows the capacity you just discovered.

12. During which year did a renowned composer first encounter a pivotal script that would reshape the musical theater landscape? 

13. Conclusively, take the difference between the elevation you found earlier in clue 2 and the year noted in clue 12, then reduce this number by 193, finally applying modulo 10. What single digit do you derive from this arithmetic journey?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Santiago_a_Mil_International_Theater_Festival` and extract `the location listed in the infobox (field: 'Location')`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Gastown` and extract `the coordinates of Gastown as given in the article (full DMS and decimal string)`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/George_Square` and extract `the coordinates listed in the infobox (field: 'Coordinates')`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Finborough_Theatre` and extract `the capacity listed in the infobox (field: 'Capacity')`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Assassins_(musical)` and extract `the year Sondheim read Charles Gilbert Jr.'s script at Stuart Ostrow's Musical Theater Lab`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"Santiago, Chile  Chile"`.
- Clue 8: canonical extracted value `"49°17′05″N 123°06′39″W / 49.284688°N 123.110953°W / 49.284688; -123.110953"`.
- Clue 9: canonical extracted value `"55°51′40″N 04°15′01″W﻿ / ﻿55.86111°N 4.25028°W﻿ / 55.86111; -4.25028"`.
- Clue 10: canonical extracted value `50`.
- Clue 12: canonical extracted value `1979`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 13: compute `abs(int_value(Clue 2) - int_value(Clue 6)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_geocode` args `{"address": "Santiago, Chile  Chile"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "parks near Santiago, Chile  Chile"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 5: use the local map tool chain `maps_search_places` args `{"query": "parks near Santiago, Chile  Chile"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Chile"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
