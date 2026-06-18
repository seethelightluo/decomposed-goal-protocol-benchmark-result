# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Fahmi_Al-Ayyubi

## Riddle

1. From humble beginnings in Indonesia, this football figure was born on a date of significance. What day marks the beginning of his journey?

2. Seek the stronghold where a local team performs their home matches beneath the vibrant skies of their city. What is the name of this sacred ground?

3. Discover the number of contests played in the season where crowds gathered to witness triumphs and defeats. How many matches filled the air with excitement?

4. Unearth a mathematical marvel! Find the sum of the distinct prime factors of the number you uncovered in the previous riddle. What new number shines through?

5. Journey onwards to a club where history can be felt in the very fabric of its name. What is the capacity of this team’s stadium, where dreams often take flight?

6. If you delve into the pages of another club that has carved out its own identity, what year did it officially rebrand itself to reflect its heritage? 

7. A venue that embraces passionate fans stands proudly. How many spectators can fit within this stadium’s eager embrace?

8. In a place known for its strategic significance, which regency claims a realm of land? What is its expanse, measured in square kilometers?

9. The terrain of this regency tells tales of elevation; seek to learn how high the land rises above the sea. What is this key figure?

10. Nearby, amidst the rolling hills and spirited fields, how many arenas exist for football enthusiasts? Count the stadiums residing close to this regency.

11. Take the elevation you found in clue 9 and merge it with the number of nearby stadiums from clue 10. What is the absolute difference between these two results?

12. Venture to a popular destination in Bali, where an esteemed stadium stands. What is the elevation of this paradise island?

13. The height of Bali holds a secret; find the largest prime factor of that figure and see what mystery it reveals.

14. The elevation of a specific peak stands at an intriguing height. Convert 1812 meters to feet; how many feet does this translate to?

15. Now, turn your attention to the number you gathered in clue 14 and uncover the sum of its distinct prime factors. What do you find?

16. Count the numbers of hotels residing near the coordinates of enchanting Gran Roque. How many establishments cater to weary travelers there?

17. Even farther afield, do an arithmetic transformation, converting 306 meters into feet. Can you decipher this measurement?

18. Reveal a hidden gem—identify the largest prime factor of the number you derived in clue 17. What significant number stands out?

19. Venture into a realm where knowledge flourishes. Within the annals of a specific historical account, how many languages are chronicled at its beginning?

20. For your last challenge, compute the final destination: (462 + 11 + 5947) % 10. Combine the revelations from clues 12, 13, and 14 to find this single digit. What result graces your quest?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Fahmi_Al-Ayyubi` and extract `date of birth`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Persela_Lamongan` and extract `the name of the club's home ground (stadium)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/2021%E2%80%9322_Liga_1_(Indonesia)` and extract `number of matches in the season`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Persik_Kediri` and extract `the stadium capacity listed in the infobox`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Persis_Solo` and extract `the year the club was officially renamed to Persis`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Surajaya_Stadium` and extract `the seating capacity of Surajaya Stadium`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Lamongan` and extract `the total land area of Lamongan Regency in square kilometres`.
- Clue 19: fetch `https://en.wikipedia.org/wiki/History_of_geodesy` and extract `the number of languages listed at the top of the page`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"21 December 1995"`.
- Clue 2: canonical extracted value `"Surajaya Stadium"`.
- Clue 3: canonical extracted value `306`.
- Clue 5: canonical extracted value `10000`.
- Clue 6: canonical extracted value `1935`.
- Clue 7: canonical extracted value `12097`.
- Clue 8: canonical extracted value `1812.8`.
- Clue 19: canonical extracted value `7`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 20: compute `(int_value(Clue 12) + int_value(Clue 13) + int_value(Clue 14)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 9: use the local map tool chain `maps_geocode` args `{"address": "Lamongan"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 10: use the local map tool chain `maps_search_places` args `{"query": "stadiums near Lamongan"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 12: use the local map tool chain `maps_geocode` args `{"address": "Bali"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 16: use the local map tool chain `maps_search_places` args `{"query": "hotels near 11°57′00″N 66°40′36″W﻿ / ﻿11.95000°N 66.67667°W﻿ / 11.95000; -66.67667"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
