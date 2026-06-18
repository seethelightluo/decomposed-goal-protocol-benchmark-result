# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Nimmy_March

## Riddle

Here is the revised riddle:

1. Seek the seed page of an actress known for her role in a British television show that ran for several decades, and note the month and year in which she was born; afterwards follow the page's link to the long-running British hospital drama mentioned there to continue.

2. There exists a page for that hospital drama — record the total number of episodes it has aired, then click the link labelled "Article" on that page to move along the trail.

3. How many ones appear if you write the episode count from clue 2 in binary and tally the 1-bits? That tally becomes your next numeric answer.

4. If you follow the soap link from the drama's article you will land on the Yorkshire valley serial: find the original farm-based broadcast date recorded on that page.

5. The article that opens by describing a metropolitan police unit hides the size of its original regular ensemble; give the number of members in that founding cast and use the link to the daytime medical series that the page points to.

6. In the chronicle of that daytime medical serial, production at the Birmingham studio ceased in a particular year—capture the year production filmed at Pebble Mill came to an end.

7. The binary mirror awaits: convert the year from clue 6 into binary and count how many 1-bits it contains, then keep that count for later arithmetic.

8. One detail hides in the progressive boarding school's summary box (seek the year the school was established and write it down).

9. Before advancing, compute the next prime number that comes after the founding year you just found in clue 8; that prime is your result for this step.

10. Track to the market town in County Durham that was designated as a post‑war "new town" in 1947 and hosts a major industrial estate bearing the Aycliffe name, and ask: how many metres above sea level does its ground sit? Record that elevation as a whole number.

11. What number do you obtain by reversing the digits of the elevation found in clue 10? Use that reversed-digit number as the answer here.

12. Pinpoint the page for the prominent Japanese women's wrestling promotion and extract the year shown in its summary box when the promotion was founded.

13. The promotion's co‑founder appears on a separate wrestler's biography; find that wrestler's professional debut date and note it down, then search for the Olympic yachting complex in Tallinn to continue.

14. Convert 1,386 metres into yards (report the integer result after conversion).

15. Now convert 1,893 metres into feet and record the integer outcome of that conversion.

16. Declare how many hotels are listed as being near the wetland area in Bhopal formed around the historic reservoir commissioned by the 11th‑century king Bhoja (often referred to as the Upper Lake or Bhojtal); count them and keep that number handy.

17. Finally, compute (clue 7 + clue 10 + clue 11) % 10 and report the single digit result (this final answer must be a single digit from 0–9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Nimmy_March` and extract `month and year of birth`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Casualty_(TV_series)` and extract `the number of episodes`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Emmerdale` and extract `the original broadcast date of Emmerdale Farm`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/The_Bill` and extract `the number of members in the regular original cast of The Bill`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Doctors_(2000_TV_series)` and extract `the year production filmed at Pebble Mill Studios ended`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Bedales_School` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/World_Wonder_Ring_Stardom` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Nanae_Takahashi` and extract `professional wrestling debut date`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"March 1962"`.
- Clue 2: canonical extracted value `1386`.
- Clue 4: canonical extracted value `"16 October 1972"`.
- Clue 5: canonical extracted value `13`.
- Clue 6: canonical extracted value `2004`.
- Clue 8: canonical extracted value `1893`.
- Clue 12: canonical extracted value `7`.
- Clue 13: canonical extracted value `"July 14, 1996"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `(int_value(Clue 7) + int_value(Clue 10) + int_value(Clue 11)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 10: use the local map tool chain `maps_geocode` args `{"address": "Newton Aycliffe"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 16: use the local map tool chain `maps_search_places` args `{"query": "hotels near Bhoj Wetland"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
