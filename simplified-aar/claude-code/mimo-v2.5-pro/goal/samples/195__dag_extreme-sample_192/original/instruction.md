# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Elastic_NV

## Riddle

1. In 2012, a company emerged, crafting solutions beyond mere data — uncover its founding year.

2. In what form do numbers transform into characters of ancient wisdom? Count the letters that reveal the year you just discovered in a Roman fashion.

3. Seek a page that delves into the lexicon of intelligent machines. How many languages does it feature links to for a global understanding?

4. The concept that binds text and technology — visit the entry that describes a system for character encoding. What is the count of languages mentioned at the top?

5. This abstract tool seeks to represent voices and sounds across cultures. What number of languages does the article on this linguistic project enumerate?

6. Move to the letter-based script of the Hellenic world. How many languages share this script's knowledge as found in its article?

7. The script that shapes a nation’s culture holds wisdom of connection. How many languages present themselves on the page discussing this unique writing system?

8. Reason about the figure you gathered earlier — what is the largest prime factor of this mysterious quantity?

9. Transition to the lively world of beats and rhythms. Determine how many languages weave through this electric genre's article.

10. Seek knowledge beyond mere words — delve into the ratings ascribed to this genre by lively audiences. What star rating do they give?

11. A vocal powerhouse reigns in pop culture — find her page. How many languages honor her presence at the top?

12. Groove to the beat of another artist who redefined the scene. What number of languages graces the article dedicated to him?

13. In the digital world of targeted advertising, one entity made its mark. What year did it come to life?

14. Count the lodging options surrounding this digital innovator. How many hotels are situated nearby?

15. The racers driven by energy and speed — explore the page that tells of this franchise. How many languages are at the helm?

16. Sum the unique prime factors that arise from the value found earlier and unveil their total.

17. Discover the speedway that opened its doors to thrill seekers. What year initiated this chapter in motorsport history?

18. Delve into the founding tale of a city that turned dreams into reality. What year did it begin its journey?

19. Once more, survey the heights of a city standing proud. What elevation rests above sea level in this urban center?

20. In the spirited backdrop of this city, quantify the dining experiences available. How many restaurants invite guests to feast?

21. Now, take the absolute difference between the elevation you uncovered and the number of restaurants — what remains when you reconcile them?

22. Return and once again regard the elevation of the city mentioned before. What value does it offer?

23. Seek a place celebrated for its rich heritage and size. What area in square miles is attributed to this locale?

24. Ascend to new heights — look up and capture the elevation of this city where history and progress merge.

25. Among cities bustling with knowledge, how many libraries extend their reach near this vibrant place?

26. Now combine your recent findings: what remains when you take the absolute difference between the elevation and the number of libraries nearby?

27. Relate the number gleaned from the previous clue to the prime realms by unveiling the next prime number after it.

28. Venture to a place known for opulence and art — how many museums populate the vicinity of this glamorous area?

29. Time is ever-flowing; calculate the days from a late November feast to early spring in 2026. How many days bridge this gap?

30. From that count, reverse its digits — what number do you unveil in this playful inquiry?

31. Finally, combine the discoveries made from clues 3, 16, 22, and 26 to compute: the absolute difference of their values minus ten, taking the result modulo 10. What single digit emerges?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Elastic_NV` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Glossary_of_artificial_intelligence` and extract `the number of languages listed in the page's language links`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Unicode` and extract `the number of languages listed at the top of the article`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/International_Phonetic_Alphabet` and extract `the number of languages listed at the top of the article`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Greek_alphabet` and extract `the number of languages the article is available in (shown near the top of the page)`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Hangul` and extract `the number of languages the Hangul article is available in (as shown at the top of the page)`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Electronic_dance_music` and extract `the number of languages the article is available in`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Beyonc%C3%A9` and extract `the number of languages listed at the top of the article`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Snoop_Dogg` and extract `the number of languages the article is available in (as shown near the top of the page)`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/DoubleClick` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Red_Bull_Racing` and extract `the number of languages the article is available in (stated near the top)`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/RFK_Racing` and extract `the opening year listed in the infobox (field: 'Opened')`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Oklahoma_City` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 23: fetch `https://en.wikipedia.org/wiki/Kalamazoo,_Michigan` and extract `the area listed in the infobox (field: '• [Urban](/wiki/Urban_area "Urban area")')`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `2012`.
- Clue 3: canonical extracted value `4`.
- Clue 4: canonical extracted value `121`.
- Clue 5: canonical extracted value `162`.
- Clue 6: canonical extracted value `160`.
- Clue 7: canonical extracted value `135`.
- Clue 9: canonical extracted value `52`.
- Clue 11: canonical extracted value `154`.
- Clue 12: canonical extracted value `87`.
- Clue 13: canonical extracted value `1996`.
- Clue 15: canonical extracted value `61`.
- Clue 17: canonical extracted value `1988`.
- Clue 18: canonical extracted value `22`.
- Clue 23: canonical extracted value `204562`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 31: compute `abs(int_value(Clue 3) - int_value(Clue 16)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 10: use the local map tool chain `maps_search_places` args `{"query": "Electronic dance music"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 14: use the local map tool chain `maps_search_places` args `{"query": "hotels near DoubleClick"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 19: use the local map tool chain `maps_geocode` args `{"address": "Oklahoma City"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 20: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Oklahoma City"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 22: use the local map tool chain `maps_geocode` args `{"address": "Oklahoma City"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 24: use the local map tool chain `maps_geocode` args `{"address": "Kalamazoo, Michigan"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 25: use the local map tool chain `maps_search_places` args `{"query": "libraries near Kalamazoo, Michigan"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 28: use the local map tool chain `maps_search_places` args `{"query": "museums near 34.07306"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
