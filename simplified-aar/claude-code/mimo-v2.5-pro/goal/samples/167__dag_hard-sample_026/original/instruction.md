# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Amparo_Rivelles

## Riddle

1. In the golden era of film, a talented actress captivated audiences; discover the age at which she departed this world. 

2. What interesting binary representation do you unveil with your answer from the previous clue? Count the 1-bits within that figure.

3. A land of creativity flaunts its silver screens — how many can be found in this country as of the year 2023?

4. Delve into a cinematic tale where the glow of gold is captured. From this narrative, how many performers bring the characters to life in the Cast section?

5. Consider the figure you unearthed in your last discovery. What is the total number of its divisors? 

6. Scale new heights! Ascend to the elevation of famed parkland, where granite cliffs touch the sky. What is the altitude under your feet in meters?

7. In what year was a mysterious noir film featuring a man of questionable dealings first released to the public gaze? 

8. Seek the entry that chronicles a tale of love marked by a crucifix — what year does this story call its own?

9. This gathering of television and media enthusiasts was sparked by a generous gift. How much did the benefactor of this event contribute in US dollars to establish the original Museum of Broadcasting?

10. A school dedicated to the magic of film offers education in a multitude of languages. How many tongues are noted on its informative page?

11. Find the elevation of the institution that nurtures countless cinematic dreams. How high does it rise above sea level?

12. What rating do visitors bestow upon the same institution, reflecting their experiences in numbers?

13. Now, unify your findings from clues 11 and 12. What do you get when you sum them together?

14. Discover the altitude at a coastal town known for its vibrant culture — what is its elevation in meters? 

15. A bustling urban center has numerous green spaces — how many parks exist in proximity to a defined address in Toronto? 

16. Referencing a historical weather snapshot, investigate the amount of sunshine measured in Trallong on a noteworthy date. How many seconds basked in golden rays?

17. The figure you just collected from Trallong holds a mathematical secret. What is the total number of its divisors? 

18. Among renowned actors, a captivating drama features a talented cast. How many members are listed in their roster? 

19. The answer unearthed regarding the cast members contains a hidden treasure. Identify the largest prime factor of that figure.

20. When was a beloved song dedicated to the state embraced by the sea and mountains first published? 

21. To conclude your adventure, compute the result of (clue 3 + clue 15) modulo 10. What single digit does that calculation reveal?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Amparo_Rivelles` and extract `the age at death shown in the article`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Spanish_cinema` and extract `the number of screens in Spain (2023)`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/La_mujer_dorada` and extract `number of cast members listed in the Cast section`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Mr._Arkadin` and extract `year the film was released`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/La_cruz_de_Marisa_Cruces` and extract `the release year listed in the infobox`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/PaleyFest` and extract `the gift amount William S. Paley provided to found the original Museum of Broadcasting (in US dollars)`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/USC_School_of_Cinematic_Arts` and extract `the number of languages listed for the article near the top`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Anita_de_Montemar` and extract `the number of cast members listed in the Cast section`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/I_Love_You,_California` and extract `the year the song was published`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `88`.
- Clue 3: canonical extracted value `3609`.
- Clue 4: canonical extracted value `10`.
- Clue 7: canonical extracted value `1955`.
- Clue 8: canonical extracted value `"1970"`.
- Clue 9: canonical extracted value `2000000`.
- Clue 10: canonical extracted value `13`.
- Clue 18: canonical extracted value `15`.
- Clue 20: canonical extracted value `1913`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 21: compute `(int_value(Clue 3) + int_value(Clue 15)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Yosemite National Park"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 11: use the local map tool chain `maps_geocode` args `{"address": "USC School of Cinematic Arts"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 12: use the local map tool chain `maps_search_places` args `{"query": "USC School of Cinematic Arts"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 14: use the local map tool chain `maps_geocode` args `{"address": "Talibon"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 15: use the local map tool chain `maps_search_places` args `{"query": "parks near 1240 Bay Street Toronto"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 16: use the local map tool chain `maps_geocode` args `{"address": "Trallong"}` -> `coords`; then `weather_historical` args `{"__from_previous": "coords", "end_date": "1970-01-01", "select": ["daily.sunshine_duration[0]"], "start_date": "1970-01-01"}` -> `sunshine`. Use the final `sunshine` value as this clue's number.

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
