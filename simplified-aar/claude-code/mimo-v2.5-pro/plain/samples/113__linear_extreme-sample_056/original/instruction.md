# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Abigail_Bauleke

## Riddle

Here is the revised riddle with the changes made:

1. Seek the Wikipedia page for a notable individual who has made significant contributions to the music of her region, and report the age shown for her in the article's opening lines.

2. There exists a page that surveys Americans whose ancestry traces to islands across the Pacific; on that article, what percentage of the total United States population do people of that group represent when counted "Alone (one race)" in the 2020 census?

3. Which reserved parliamentary seats for indigenous people in New Zealand are tracked by a dedicated article, and how many such electorates have been recorded for each general election since 2008?

4. If you arrive at the entry about historically mixed-heritage communities in the American South, count how many top-level sections appear in its table of contents.

5. The number you obtained in clue 4 — convert that number to binary and tell how many 1-bits appear in its binary representation.

6. In a short article about indigenous peoples within Uruguay, extract the total Indigenous population reported by the 2023 census.

7. The United Kingdom's counts include a figure for the demographic category that combines "White" ethnicity with British national identity (the Wikipedia entry devoted to that specific demographic group); read the population total given for that group in the 2021/22 census.

8. (Look in the section titled for the Naga Club.) How many branches of that club are listed there?

9. Find the Wikipedia overview article that describes municipal and local government arrangements across Australia (the national survey page covering councils, shires and similar local authorities) and report how many subsections are listed under the table-of-contents entry for "Types of local government."

10. Name the current representative of the California State Assembly district numbered 13 as shown at the top of that district's page.

11. On the page summarizing the Nevada state senate election set for 2024, how many state senate seats are slated to be contested?

12. Take the numeric answer from clue 11 and state the next prime number that comes after it.

13. At Chiswick by the Thames, look up the ground elevation above sea level for that locality and record the value in metres.

14. Near the address 704 South 2nd Street, Minneapolis, count how many stadiums show up when searching for nearby stadiums.

15. Compute the digital root of the stadium count you produced in clue 14 (iterate summing digits until you reach a single digit).

16. What is the elevation above sea level, in metres, for Shillong as given by a geographic lookup?

17. Perform a geographic elevation lookup for Wales (a representative point in the country) and note the elevation in metres shown.

18. Reverse the digits of the elevation you obtained in clue 17 to form a new number (for example, 123 → 321).

19. Look up the elevation above sea level, in metres, for Thornbury in Devon and write down that figure.

20. How many positive divisors does the elevation number from clue 19 have?

21. Convert 10 kilometres into miles and give the integer result obtained by rounding down (i.e., the whole miles).

22. Finally, compute (clue 4 + clue 11 + clue 15) modulo 10; that final value is a single digit between 0 and 9 — give that digit.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Abigail_Bauleke` and extract `age as shown in the article`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Pacific_Islander_Americans` and extract `the percentage of the total US population represented by Pacific Islander Americans 'Alone (one race)' (2020 census)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/M%C4%81ori_electorates` and extract `the number of Māori electorates in each general election since 2008`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Creole_of_color` and extract `the number of top-level sections listed in the table of contents`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Indigenous_peoples_in_Uruguay` and extract `the total Indigenous population according to the 2023 census`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/White_British` and extract `United Kingdom White British population according to the 2021/22 Census`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Naga_nationalism` and extract `number of branches of the Naga Club`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Local_government_in_Australia` and extract `the number of subsections under 'Types of local government' in the table of contents`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/California%27s_13th_State_Assembly_district` and extract `the current representative of the district`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/2024_Nevada_State_Senate_election` and extract `the number of Nevada Senate seats up for election`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `24`.
- Clue 2: canonical extracted value `0.21`.
- Clue 3: canonical extracted value `7`.
- Clue 4: canonical extracted value `10`.
- Clue 6: canonical extracted value `223964`.
- Clue 7: canonical extracted value `50858508`.
- Clue 8: canonical extracted value `2`.
- Clue 9: canonical extracted value `2`.
- Clue 10: canonical extracted value `"Rhodesia Ransom"`.
- Clue 11: canonical extracted value `10`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `(int_value(Clue 4) + int_value(Clue 11) + int_value(Clue 15)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 13: use the local map tool chain `maps_geocode` args `{"address": "Chiswick"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 14: use the local map tool chain `maps_search_places` args `{"query": "stadiums near 704 South 2nd Street Minneapolis"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 16: use the local map tool chain `maps_geocode` args `{"address": "Shillong"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 17: use the local map tool chain `maps_geocode` args `{"address": "Wales"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 19: use the local map tool chain `maps_geocode` args `{"address": "Thornbury, Devon"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
