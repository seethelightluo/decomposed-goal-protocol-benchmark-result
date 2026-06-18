# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Cultural_Palace_of_Nationalities

## Riddle

Here is the revised riddle:

1. Seek the page for a significant architectural landmark in Beijing that serves as a venue for various cultural exhibitions and events: read its introductory lines and tell me the month and year in which the building was completed or first opened. From that article follow the link that names the wide ceremonial avenue running east–west through Beijing's central axis.

2. There exists a Wikipedia entry for that grand east–west boulevard; on its page determine into how many distinct sections the avenue is commonly divided. Afterwards, chase down the modern global geodetic reference system used by GPS (search for the system, not the acronym) to continue.

3. What does that geodetic-reference article say if you convert a length of two metres into feet? Give the integer number of feet (rounding down).

4. If you take the integer from clue 3, transform it by replacing it with the sum of its distinct prime factors — that new number is your answer to this step.

5. The article whose opening mentions the century‑old hotel near Tiananmen holds a statement about how far that hotel lies from the city's principal railway station; extract that distance as a number (use the numeric distance given on the page).

6. In surveying lore, metres are often compared with yards: convert a length of 1.5 metres into yards and give the integer result (round down).

7. Imagine the encyclopaedic article devoted to China’s township-level administrative units; what elevation above sea level, in metres, is associated with the coordinates connected to that topic? Report that elevation as a numeric value.

8. (As a numerical twist) take the elevation value you just found and replace it by the sum of its distinct prime factors — that transformed total is the answer for this clue.

9. At last — compute the following using only the numeric answers you uncovered: take the absolute difference between clue 3 and clue 4, reduce that by taking it modulo the numeric value from clue 5, and finally give that result modulo 10. In formula form: (abs(clue3 - clue4) % clue5) % 10. The final answer should be a single digit (0–9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Cultural_Palace_of_Nationalities` and extract `the month and year the Cultural Palace of Nationalities was built`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Chang%27an_Avenue` and extract `how many parts the Avenue consists of`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Beijing_Hotel` and extract `the distance from Beijing railway station`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"September 1959"`.
- Clue 2: canonical extracted value `2`.
- Clue 5: canonical extracted value `1.5`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 9: compute `abs(int_value(Clue 3) - int_value(Clue 4)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 7: use the local map tool chain `maps_geocode` args `{"address": "Townships of China"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
