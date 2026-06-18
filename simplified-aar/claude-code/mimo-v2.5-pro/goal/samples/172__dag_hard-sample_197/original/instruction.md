# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/IBM

## Riddle

1. Unearth the legacy of computing by tracing the roots of a titan whose name is synonymous with business technology; how many entries are in the 'People and culture' section of its contents?

2. To advance into the world of voices, what is the count of languages in which a certain inventor’s story is told on his Wikipedia page?

3. Ascend to the heights of history where America’s first crewed space program launched. Within its contents, how many languages narrate its journey?

4. As you dive deeper into the digital age, discover the birth month and year of a company that pioneered online advertising techniques. What were the details of its inception?

5. Shine a light on the political arena of 2016; what is the number of languages permitting access to this pivotal election's page?

6. At the crossroads of influence, uncover the height above sea level for the landmark event of 2016 that changed the political landscape. What elevation does it hold?

7. Think beyond the ballot; how many universities congregate near this landmark of democracy?

8. Now, merge your recent explorations: add the elevation you found in clue 6 to the university count from clue 7.

9. Delve into the shadows of history — what is the number of subsections under 'Aftermath and legacy' on a page that recounts one of the darkest chapters of human events?

10. Shift from darkness to a broader view: what is the language count for the page detailing the systematic atrocity of historic proportions?

11. Close by turning your attention to palate pleasers; how many restaurants can be found in proximity to the page detailing these crimes against humanity?

12. Venturing into the world of a persecuted group, how many languages convey their story on their Wikipedia page?

13. Journey to the stars, and calculate the days spanning from the dawn of 1996 until a milestone in March 2026 linked to human space exploration. How many days separate them?

14. Within the binary realm of numbers, how many 1-bits can be found in the representation of your answer from clue 13?

15. Explore the next chapter in space, where the second human spaceflight program found its footing. What is the count of languages this page is open to?

16. Once again, reflect on binary: how many 1-bits appear in the representation of your last discovery from clue 15?

17. Seek out a region known for its rich cultural tapestry and industrial strength. How many population centers are listed in this area’s infobox?

18. To grasp the monetary pulse of a nation, convert 115 kilometers into miles. What distance do you find?

19. Once more, unravel the digits of the value from clue 18; what sum do they yield?

20. Map the flavors of discovery around a prominent military installation—how many eateries rest in its vicinity?

21. As an exercise in mathematical wonder, how many divisors does the count of those eateries hold? 

22. Finally, compute the digital root of (the sum of clue 8, the count from clue 11, and your result from clue 18). What single digit emerges from this calculation?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/IBM` and extract `the number of entries listed under 'People and culture' in the Table of contents (including nested sub-subsections)`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Alexander_Graham_Bell` and extract `the number of languages the article is available in (as shown next to the title)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Project_Mercury` and extract `the number of languages listed in the interlanguage links at the top of the article`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/DoubleClick` and extract `the month and year the company was founded (as listed in the infobox)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/2016_United_States_presidential_election` and extract `the number of languages listed at the top of the article`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/The_Holocaust` and extract `the number of subsections under 'Aftermath and legacy' in the Contents`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Genocide` and extract `the number of languages the article is available in`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Uyghurs` and extract `the number of languages listed at the top of the article`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Project_Gemini` and extract `the number of languages in which the article is available`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Lehigh_Valley` and extract `the number of population centers listed in the infobox`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `3`.
- Clue 2: canonical extracted value `133`.
- Clue 3: canonical extracted value `53`.
- Clue 4: canonical extracted value `"February 1996"`.
- Clue 5: canonical extracted value `77`.
- Clue 9: canonical extracted value `4`.
- Clue 10: canonical extracted value `115`.
- Clue 12: canonical extracted value `115`.
- Clue 15: canonical extracted value `53`.
- Clue 17: canonical extracted value `3`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `digital_root(int_value(Clue 8) + int_value(Clue 11) + int_value(Clue 18))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "2016 United States presidential election"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "universities near 2016 United States presidential election"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 11: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Genocide"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 20: use the local map tool chain `maps_search_places` args `{"query": "restaurants near 30°29′22″N 86°32′32″W﻿ / ﻿30.48944°N 86.54222°W﻿ / 30.48944; -86.54222"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
