# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Commodore_Hotel_(Portland,_Oregon)

## Riddle

1. Begin your journey at a renowned lodging space in Portland, iconic for its history. In what year did this elegant structure first welcome guests?

2. If the year you unearthed was a day of the week like no other, which one would it be on the first of January? Represent it numerically, with Monday as one and Sunday as seven.

3. Track down the towering figure who led a legendary NBA team, famed for his strategic mind. What is his measured height, expressed in feet and inches?

4. Within the pages of basketball history, discover the gentleman drafted in 1958—what position did he hold in that monumental selection?

5. Seek the next prime number that springs to mind after that significant round count found previously. 

6. A celebrated coach stood tall in the world of collegiate basketball—how high was this mentor, measured in feet?

7. A renowned coaching career blossomed in Kentucky across multiple memorable seasons. How many years did this coach rally his team to glory?

8. Next, focus on an historic mansion that whispers tales of the past. What is the elevation in feet above sea level at the address where it resides?

9. Uncover the achievements of a female basketball player who made waves in college. What institution did she represent, and during which years did she play?

10. If you hit the road from an iconic spot in New Mexico to the heart of Portland, how many minutes would your journey take?

11. A curious transformation awaits! What figure do you get when you flip the digits of the travel duration number extracted earlier? 

12. In the realm of sports accolades, how many different athletic disciplines receive recognition through the esteemed award you seek?

13. Venture to discover the moment this influential sports channel made its grand debut. When did it first go live?

14. Nearby the broadcasting hub, how many places of worship stand tall and proud? Count them carefully.

15. In the dynamic world of music culture, find out how many different language links grace the top of an article about a vibrant new genre. 

16. Onward to the air force lore, convert six kilometers into miles — what figure do you arrive at?

17. After exploring the narratives and numbers, compute the absolute difference between clue 4 and clue 6, reduced modulo 10. Your answer will reveal a single digit, leading you to the treasure.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Commodore_Hotel_(Portland,_Oregon)` and extract `the year the building was built`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Jack_Ramsay` and extract `Jack Ramsay's listed height in feet and inches`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Hal_Greer` and extract `the round in which Hal Greer was selected in the 1958 NBA draft (numeric)`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Al_McGuire` and extract `the height listed in the infobox (field: 'Listed height')`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Adolph_Rupp` and extract `Years Adolph Rupp was head coach at Kentucky`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Lynette_Woodard` and extract `college and years Lynette Woodard played there`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Honda_Sports_Award` and extract `the number of sports the Honda Sports Award is given in`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Fox_Sports_1` and extract `the launch date of Fox Sports 1`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Hyperpop` and extract `the number of language links shown at the top of the article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1925`.
- Clue 3: canonical extracted value `"6 ft 1 in"`.
- Clue 4: canonical extracted value `2`.
- Clue 6: canonical extracted value `6`.
- Clue 7: canonical extracted value `"1930–1972"`.
- Clue 9: canonical extracted value `"Kansas (1977–1981)"`.
- Clue 12: canonical extracted value `12`.
- Clue 13: canonical extracted value `"August 17, 2013"`.
- Clue 15: canonical extracted value `23`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `abs(int_value(Clue 4) - int_value(Clue 6)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 8: use the local map tool chain `maps_geocode` args `{"address": "525 Esplanade"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 10: use the local map tool chain `maps_directions` args `{"destination": "1609 SW Morrison Street Portland", "mode": "driving", "origin": "NM 63 SW of jct. with NM 50"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 14: use the local map tool chain `maps_search_places` args `{"query": "churches near Fox Sports 1"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
