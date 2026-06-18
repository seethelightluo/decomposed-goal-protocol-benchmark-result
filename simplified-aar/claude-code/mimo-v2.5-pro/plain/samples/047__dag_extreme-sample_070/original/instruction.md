# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/USS_Kitkun_Bay

## Riddle

1. Seek the illustrious escort carrier named after an island in Hawaii. What measurement defines its length in meters?

2. A fleet planned many vessels of the sunshine name; how many of this class were envisioned in total?

3. The number you just uncovered holds prime secrets. Reveal the sum of its distinct prime factors.

4. This vessel’s length was 512 meters; convert that to feet. 

5. There's a tale to tell of carriers: how do their dimensions generally compare to those of the grander fleet carriers?

6. What fierce engagement marked a strategic turning point for these sea protectors, and on what date did it unfold?

7. Ascend to the heights of this engagement's location — what is its elevation in meters?

8. Seek the sanctuaries that grace the vicinity of this fateful battleground; how many churches can you count nearby?

9. Combine the elevation of the previous stop with the number of churches nearby. What is the resulting sum?

10. The path continues to a notable carrier; how many days stretch from its commissioning on October 25, 1944, to March 15, 2026?

11. Seek the next prime that follows the count of days your last calculation revealed.

12. Discover the artillery piece that shares a name with a popular Swedish furniture outlet; how many of its type were produced?

13. In the district known for its coastal views, what is the height above sea level? 

14. There’s another gun to account here; how many of the smaller caliber 20 mm cannons were manufactured?

15. For the larger artillery, known by its five-inch designation, note the range of mount masses — from what minimum to what maximum?

16. The great fortifications are surrounded; what is the least caliber (in millimeters) defined for heavy anti-aircraft weaponry?

17. How many medical facilities are located near a district celebrated for its vibrant life?

18. Here lies a shipyard known for its productivity; tally the total ships yielded from its hands.

19. Find the largest prime factor hidden within that formidable number you just found.

20. The regional governance seat dauntingly overlooks the sea; what is its elevation?

21. A curious transformation awaits — what number emerges when the digits of the previous elevation are reversed?

22. Time to consult the maritime lore: what interval exists between the launch and commissioning of a famous ironclad?

23. Mystery surrounds the first letter of the vessel’s name; what is its alphabetical position (A=1, B=2, ...)?

24. High peaks are notorious; what is the elevation found across the provinces that nestle this land?

25. To the bustling port — what was the total container movement registered in 2018, measured in TEU?

26. In the fortress of Real Felipe, a siege ended an era; how many days did the conflict persist?

27. Combine your results from clues 2 and 9, then compute the expression: (50 + 202) % 10.

The final answer is a single digit (0-9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/USS_Kitkun_Bay` and extract `the length listed in the infobox (field: 'Length')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Casablanca-class_escort_carrier` and extract `the number of Casablanca-class escort carriers planned`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Escort_carrier` and extract `the typical length of escort carriers compared to larger fleet carriers`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Battle_off_Samar` and extract `the date of the Battle off Samar`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Bofors_40_mm_Automatic_Gun_L/60` and extract `the number of L/60 guns built`.
- Clue 14: fetch `https://en.wikipedia.org/wiki/Oerlikon_20_mm_cannon` and extract `the total number of Oerlikon 20 mm cannons built`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/5%22/38_caliber_gun` and extract `mount mass range for the 5"/38 (varied from ... to ...)`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Dual-purpose_gun` and extract `the minimum calibre of heavy anti-aircraft guns mentioned (in millimetres)`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Kaiser_Shipyards` and extract `the total number of ships built by Kaiser Shipyards`.
- Clue 22: fetch `https://en.wikipedia.org/wiki/Ship_commissioning` and extract `time between launch and commissioning for USS Monitor as stated in the article`.
- Clue 25: fetch `https://en.wikipedia.org/wiki/Port_of_Callao` and extract `the port movement in 2018 (TEU)`.
- Clue 26: fetch `https://en.wikipedia.org/wiki/Real_Felipe_Fortress` and extract `duration of the siege that ended Spain's presence in Peru and South America`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `512`.
- Clue 2: canonical extracted value `50`.
- Clue 5: canonical extracted value `"half the length"`.
- Clue 6: canonical extracted value `"October 25, 1944"`.
- Clue 12: canonical extracted value `">60,000 (L/60)"`.
- Clue 14: canonical extracted value `124734`.
- Clue 15: canonical extracted value `"29,260 lb (13,270 kg) to 170,653 lb (77,407 kg)"`.
- Clue 16: canonical extracted value `76`.
- Clue 18: canonical extracted value `1490`.
- Clue 22: canonical extracted value `"less than three weeks"`.
- Clue 25: canonical extracted value `2340657`.
- Clue 26: canonical extracted value `"two-year"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 27: compute `(int_value(Clue 2) + int_value(Clue 9)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 7: use the local map tool chain `maps_geocode` args `{"address": "Battle off Samar"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 8: use the local map tool chain `maps_search_places` args `{"query": "churches near Battle off Samar"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 13: use the local map tool chain `maps_geocode` args `{"address": "La Punta District"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 17: use the local map tool chain `maps_search_places` args `{"query": "hospitals near Bellavista District"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 20: use the local map tool chain `maps_geocode` args `{"address": "Regional Government of Callao"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 24: use the local map tool chain `maps_geocode` args `{"address": "Provinces of Peru"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
