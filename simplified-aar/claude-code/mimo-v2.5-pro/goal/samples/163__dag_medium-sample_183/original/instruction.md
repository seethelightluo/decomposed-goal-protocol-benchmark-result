# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Robinhood_Markets

## Riddle

1. A pioneer of modern finance founded in a year that marked a shift in how investors engage with the market — what year did this platform first appear? 

2. Find the moment before the market trembled, when the Dow Jones Industrial Average reached its peak, trailed closely by turmoil. What date was that high point captured with anticipation?

3. New York was not just a bustling metropolis; it became the epicenter of a global crisis. From where did the initial outbreak ripple through the streets and into the hearts of its citizens?

4. In a city once burdened by a health emergency, seek the heights of an eastern metropolis — how high is the ground beneath the bustling life of Wuhan in meters?

5. As you explore Wuhan’s shadow, count the number of healing centers that stand nearby — how many hospitals can you uncover in that region?

6. Now take the answers you uncovered from clues 4 and 5, and bring them together by summing their numerical treasures. What new figure appears from this combination?

7. Whispers of power echo from the halls of Congress — discover how many languages can a certain New York representative’s page be read in?

8. Cast light upon the future by seeking the next prime number following the linguist's count you just made. What number stands ahead in the line of order?

9. Travel to the land where the capital city sits at a notable elevation — how high does Abuja rise above the sea in meters?

10. Seek a legislative body that governs with keen oversight — how many subsections decorate the section detailing Membership, qualifications, and apportionment?

11. Walking the streets of the Music City, note how many literary havens lie near the heart of Nashville at 36.16222 degrees latitude. 

12. Reflect on a mathematical journey as you sift through the libraries found; sum up the distinct prime factors of that number you found. What total emerges from this amalgamation of parts?

13. In the final reckoning, compute the digital root of the total you’ve amassed from clues 4, 7, 9, and 10 by adding them together first: what is the result of digital_root(11 + 74 + 498 + 6)? Remember, the answer should reveal a single digit (0-9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Robinhood_Markets` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/2020_stock_market_crash` and extract `the date of the pre-crash high mentioned in the DJIA image caption`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/COVID-19_pandemic_in_New_York_City` and extract `the location of the first outbreak as listed in the infobox`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Alexandria_Ocasio-Cortez` and extract `the number of languages the article is available in (as shown near the top)`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/US_House` and extract `the number of subsections listed under Membership, qualifications, and apportionment`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `18`.
- Clue 2: canonical extracted value `"12 February"`.
- Clue 3: canonical extracted value `"Wuhan, Hubei, China"`.
- Clue 7: canonical extracted value `74`.
- Clue 10: canonical extracted value `6`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 13: compute `digital_root(int_value(Clue 4) + int_value(Clue 7) + int_value(Clue 9) + int_value(Clue 10))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 4: use the local map tool chain `maps_geocode` args `{"address": "Wuhan, Hubei, China"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 5: use the local map tool chain `maps_search_places` args `{"query": "hospitals near Wuhan, Hubei, China"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 9: use the local map tool chain `maps_geocode` args `{"address": "Abuja 9°4′N 7°29′E﻿ / ﻿9.067°N 7.483°E﻿ / 9.067; 7.483"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 11: use the local map tool chain `maps_search_places` args `{"query": "libraries near 36.16222"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
