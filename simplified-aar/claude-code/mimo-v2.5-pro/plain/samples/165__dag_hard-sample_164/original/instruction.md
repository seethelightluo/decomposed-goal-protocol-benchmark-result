# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Freeport-McMoRan

## Riddle

1. A giant in the copper and gold game was born in a year starting with one and followed by two other digits. Seek its founding year.

2. Nearby, there lies a community of worship. Count the houses of faith that stand close to the giant's roots.

3. Venture onward to a radioactive element. How far, in miles, does this miracle of nature stretch, when converted from its original 1912 kilometers?

4. Journey to a precious metal known to glimmer — how many languages can speak its name under the title of its Wikipedia entry?

5. The figure uncovered in the previous clue, when transformed to a Roman numeral, yields a new set of characters. Count how many letters comprise this illustrious numeral.

6. Find a mining rival founded in a year between the first and the second great wars. What year did its creators join the corporate fray?

7. In a city known for black gold's role in history, discover how many sections lay beneath the Violations and Accidents chapter.

8. Travel to the nation's capital — what is the elevation that marks the height of this pivotal city?

9. Flip the digits of the elevation you just discovered. What number emerges from this transformation?

10. Visit a great body of water nestled between nations. How many subsections exist beneath the Border countries heading in its article?

11. Here, in a coastal metropolis rich in culture, how many institutions dedicated to art and education survey the museums nearby?

12. The result from the previous excitement deserves further analysis. Determine the count of 1-bits found in the binary representation of that number.

13. Turn your attention to a land of shifting sands and rich history. Within the span of several decades marked by occupation, uncover the years found in the wrinkled folds of its past.

14. Beneath the sky of this diverse land, how high does the ground rise to meet it? Investigate the altitude of this expansive region.

15. In a realm known for its ancient temples, count those sacred structures dotting its landscape.

16. Combine the figures from the previous two clues and take the absolute difference: between the elevation you just found and the number of temples near it. What remains?

17. Discover the world of alternative energies — how many languages weave through the fabric of knowledge on this topic?

18. A region defined by shallow waters and sandy shores has states that bask in the sun. How many states claim a shore along this sparkling expanse?

19. The number reflected in the heart of our sun-kissed region isn't just singular; uncover how many divisors can divide that value evenly.

20. A vibrant city at the crossroads of commerce lies before you. Retrieve the geographical coordinates that declare its place on Earth.

21. Finally, bring together the truths emerging from previous clues. Take the absolute difference between the outputs of clues 5 and 11, then apply modulo 10 to find a single-digit answer that completes your quest.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Freeport-McMoRan` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Gold` and extract `the number of language links shown under the article title`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Rio_Tinto_(corporation)` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/BP` and extract `the number of main subsections under Violations and accidents in the table of contents`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Caspian_Sea` and extract `the number of subsections under the Border countries subsection`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Libya` and extract `the years given in the 'Italian colonisation and Allied occupation' subsection heading`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Energy_development` and extract `the number of languages the article is available in (listed at the top)`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Gulf_Coast` and extract `the number of U.S. states listed as having a shoreline on the Gulf of Mexico`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/Houston,_Texas` and extract `the coordinates listed in the infobox (field: 'Coordinates')`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1912`.
- Clue 4: canonical extracted value `234`.
- Clue 6: canonical extracted value `29`.
- Clue 7: canonical extracted value `8`.
- Clue 10: canonical extracted value `4`.
- Clue 13: canonical extracted value `"1911–1951"`.
- Clue 17: canonical extracted value `14`.
- Clue 18: canonical extracted value `5`.
- Clue 20: canonical extracted value `"29.76278, -95.38306"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 21: compute `abs(int_value(Clue 5) - int_value(Clue 11)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_search_places` args `{"query": "churches near Freeport-McMoRan"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 8: use the local map tool chain `maps_geocode` args `{"address": "Washington"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 11: use the local map tool chain `maps_search_places` args `{"query": "museums near Dalian"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 14: use the local map tool chain `maps_geocode` args `{"address": "Libya"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 15: use the local map tool chain `maps_search_places` args `{"query": "temples near Libya"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
