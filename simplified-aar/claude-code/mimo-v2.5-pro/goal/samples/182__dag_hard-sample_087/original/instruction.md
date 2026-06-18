# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Bestial_Warlust

## Riddle

1. Unearth the page chronicling the sounds of violence and chaos associated with bestiality; how many albums from this brutal genre emerged in the mid-nineties?

2. What page showcases a subculture where faith intertwines with the fury of metal? Seek the number of bands that gained recognition as merging these two worlds in the 2000s.

3. Delve into an article that explains musical blends pushing boundaries — how many languages are represented by the links at the top of your next destination?

4. In the realm of creativity, a vibrant genre once flourished. Count the number of libraries that surround this scene, searching near the hub where metal reshapes itself.

5. Track down a sub-genre where the heavy impact meets relentless rhythms. How many local scenes can you uncover from the associated infobox?

6. If you seek knowledge about an Eastern city known for its clashes, discover how high it sits over the ocean.

7. Journey on to find out how many stadiums can be seen from this bustling borough within the same area.

8. Merge your findings from clues 6 and 7 to obtain a new number by taking the absolute difference between the elevation and stadium count.

9. In a realm where emotions capture the essence of music, explore an article that reveals how many stylistic roots this genre has traced.

10. Seek out the page where a sound infuses hip-hop with hardcore; what is the count of languages linked at the article’s beginning?

11. Unlock the hidden potential: reverse the digits of the number you discovered in clue 10 — what new value do you wield?

12. At the crossroads of viral soundscapes, uncover the year when a particular track ignited interest in this electronic genre; what year was it?

13. Shift your focus to a format celebrated in collections of music. From kilometers to miles, what distance does three kilometers convert to?

14. Investigate a medium for sharing music's essence. Determine how many minutes typically accompany each side of a classic LP during its golden era.

15. Journey farther into the craft of skilled performers; how many common instruments specialize in the rhythm section as detailed in this artist's guide?

16. Reason through the figure from clue 15: what is the next prime number that follows it?

17. Locate the page detailing the heart of a metropolitan area; count how many places of worship exist nearby.

18. Find out who is a celebrated figure in the world of music and the genres he traverses — how many genres does the article highlight?

19. Contemplate your discovery from clue 18: what is the sum of the digits of the value you just found?

20. Seek the narrative outlining the academic study of music styles; how many languages does this article contain at its onset?

21. As politics often shape society, examine the height above sea-level in the land of governance depicted in your search; what is the elevation?

22. Reflect on this elevation by providing its reverse — transform it into a different form with digits in backward order.

23. Finally, compute the outcome of your findings using these clues: take the absolute difference of clue 4 and clue 19, subtract clue 22 from that result, and reduce it modulo 10. What numeric answer emerges from this puzzle?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Bestial_Warlust` and extract `the number of black/death metal albums recorded in the mid-nineties`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Christian_death_metal` and extract `the number of metalcore bands listed as having received labels of Christian death metal in the 2000s`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Post-metal` and extract `the number of language links shown near the top of the page`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Beatdown_hardcore` and extract `the local scenes listed in the infobox`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Screamo` and extract `the number of stylistic origins listed in the infobox`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Crunkcore` and extract `the number of language links listed at the top of the article`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Hyperpop` and extract `the year in which the genre experienced a rise in popularity due to the virality of 'Money Machine'`.
- Clue 14: fetch `https://en.wikipedia.org/wiki/Double_album` and extract `the approximate number of minutes of music per side on an LP record`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Session_musician` and extract `the number of common rhythm section instruments listed as specializations`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Don_Was` and extract `the number of genres listed in the infobox`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/Genre_studies` and extract `the number of languages listed at the top of the article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `2`.
- Clue 2: canonical extracted value `4`.
- Clue 3: canonical extracted value `32`.
- Clue 5: canonical extracted value `"Boston, New York"`.
- Clue 9: canonical extracted value `3`.
- Clue 10: canonical extracted value `12`.
- Clue 12: canonical extracted value `"2019"`.
- Clue 14: canonical extracted value `22`.
- Clue 15: canonical extracted value `4`.
- Clue 18: canonical extracted value `5`.
- Clue 20: canonical extracted value `3`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 23: compute `abs(int_value(Clue 4) - int_value(Clue 19)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 4: use the local map tool chain `maps_search_places` args `{"query": "libraries near Post-metal"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Boston, New York"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "stadiums near Boston, New York"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 17: use the local map tool chain `maps_search_places` args `{"query": "churches near Greater Bridgeport"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 21: use the local map tool chain `maps_geocode` args `{"address": "Politics of Afghanistan"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
