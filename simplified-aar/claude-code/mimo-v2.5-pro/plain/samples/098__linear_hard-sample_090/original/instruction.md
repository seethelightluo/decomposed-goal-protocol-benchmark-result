# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Telephone_numbers_in_Burkina_Faso

## Riddle

1. Seek the gateway communications for a landlocked nation in West Africa — what digits connect you to Burkina Faso?

2. Within the realm of South America, how many subdivisions carry official codes for the country whose coast hugs the Atlantic?

3. At what height does the desert expanse of a certain Middle Eastern region rise above sea level? 

4. In the land of Shakespeare and Big Ben, which institutions in Geneva create the official nomenclature for this storied nation? 

5. A detail resides within the previous name — can you determine the position of its leading letter in the alphabet? 

6. Discover the abbreviation that represents the essential framework used to define our place on this planet’s surface.

7. What vast network stretches across Brazil, measuring the distance of navigable roads in kilometers as recorded come 2023?

8. Delve into a form of writing used by the followers of a particular faith in Indonesia—what classification does this script belong to?

9. How many repositories of knowledge stand in proximity to a script whose letters dance in embellishment?

10. Take note of the name derived from the previous clue — how many melodic voices resonate within its vowel sounds? 

11. Turn your focus to an ancient dynasty; until what year did the initial kingdom govern vast territories in the north of Korea?

12. Ascend to the heights of a Brazilian locale named like a historic figure — what elevation can you find there?

13. In the lush gardens of a royal establishment, what are the precise coordinates given in degrees for its location?

14. When converting a certain 26 kilometers to its mile equivalent, what distance emerges for travelers seeking to traverse this route?

15. In the demographic records, take the miles just calculated, and what fate awaits when you sum their digits?

16. In a historic ground where conflict once raged, what is the area measured in acres that encompasses this sacred military site?

17. Finally, apply your insights! Compute the digital root of the sum derived from clues 3, 5, and 10. What single digit emerges from your calculation?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Telephone_numbers_in_Burkina_Faso` and extract `Country calling code`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/ISO_3166-2:BR` and extract `the number of states for which ISO 3166-2 codes are defined for Brazil`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/ISO_3166-2:GB` and extract `the organizations that provide the codes and structures for the United Kingdom to ISO in Geneva`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Spatial_reference_systems` and extract `the abbreviation for Coordinate reference system as given in the opening paragraph`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Brazilian_Highway_System` and extract `the total length of the Brazilian road system as of 2023 (in kilometres)`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Pegon_script` and extract `the script type as given in the infobox`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Names_of_Korea` and extract `the year until which Gojoseon controlled northern Korea and part of Manchuria`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Kew_Palace` and extract `the decimal coordinates of Kew Palace as given in the infobox (latitude; longitude)`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Gettysburg_National_Military_Park` and extract `area of the park in acres as listed in the infobox (as of 2020)`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"+226"`.
- Clue 2: canonical extracted value `26`.
- Clue 4: canonical extracted value `"British Standards (BS) and the Office for National Statistics (ONS)"`.
- Clue 6: canonical extracted value `"CRS"`.
- Clue 7: canonical extracted value `1720700`.
- Clue 8: canonical extracted value `"Abjad"`.
- Clue 11: canonical extracted value `"108 BC"`.
- Clue 13: canonical extracted value `"51.48389; -0.29500"`.
- Clue 16: canonical extracted value `6032`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `digital_root(int_value(Clue 3) + int_value(Clue 5) + int_value(Clue 10))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_geocode` args `{"address": "Emirate of Kuwait"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 9: use the local map tool chain `maps_search_places` args `{"query": "libraries near Abjad"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 12: use the local map tool chain `maps_geocode` args `{"address": "Tabaí"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
