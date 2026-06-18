# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/British_Business_Bank

## Riddle

Here is the revised riddle with the direct Wikipedia title reference removed:

1. Seek the financial institution established by the UK government to support small businesses and discover which town or address houses its headquarters; then follow the linked government department that sponsors business policy mentioned on the bank’s page.  

2. What date marks the formation of that government department — the ministry historically responsible for combining business, innovation and skills?  

3. How many minutes would a driving route take from the town served by the railway station in Giffnock to the city of Sheffield, according to a typical driving-directions lookup?  

4. Before moving on, take the driving-duration figure you just found and add its digits together to produce a new number.  

5. Now consult the current ministry tasked with business and trade (the successor to the department you just dated) and record the date when it was established.  

6. Compute the absolute number of days between 7 February 2023 and 16 March 2026 — report that day-count as a single integer.  

7. Take that day-count and write it in binary; how many 1-bits appear in that binary representation?  

8. Locate the article that explains corporate law in Britain and note the year cited for the Companies Act mentioned there.  

9. Using a map-style lookup for the article about American campaigns during the First World War, report the elevation (in metres) associated with the place you obtain from that lookup.  

10. Read the page on American corporate law and extract the year given for the Securities and Exchange Act as stated in the opening paragraph.  

11. Find the trade body that represents UK book and journal publishers and, in the section describing how it is governed, count how many representatives are elected from the membership to sit on its council.  

12. Reverse the digits of that council-representative number you just counted to form a new integer (for example, 31 becomes 13).  

13. For the large public park at the heart of Boston, run a nearby-places search and count how many restaurants the search returns.  

14. After that tally, identify the next prime number strictly greater than the restaurant count you obtained.  

15. Visit the major research institute devoted to cancer studies and take the year given for its founding from the article’s infobox-like summary.  

16. On the page about British rhythm and blues, discover the year in which a visit by Muddy Waters inspired musicians Cyril Davies and Alexis Korner.  

17. Finally, compute the digital root of (clue 8 + clue 14 + clue 16) — i.e., add the three clue values, then repeatedly sum the digits of the result until a single digit remains; that final single digit (0–9) is your answer.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/British_Business_Bank` and extract `the headquarters location listed in the infobox`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Department_for_Business,_Innovation_and_Skills` and extract `date the Department for Business, Innovation and Skills was formed`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Department_for_Business_and_Trade` and extract `date the department was formed (Formed)`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/United_Kingdom_company_law` and extract `the year of the Companies Act mentioned`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/United_States_corporate_law` and extract `the year of the Securities and Exchange Act mentioned in the opening paragraph`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/The_Publishers_Association` and extract `number of representatives elected from the membership on the PA Council`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Institute_of_Cancer_Research` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/British_R%26B` and extract `the year of Muddy Waters' visit that influenced Cyril Davies and Alexis Korner`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"Sheffield"`.
- Clue 2: canonical extracted value `"5 June 2009"`.
- Clue 5: canonical extracted value `"7 February 2023"`.
- Clue 8: canonical extracted value `"2006"`.
- Clue 10: canonical extracted value `"1934"`.
- Clue 11: canonical extracted value `20`.
- Clue 15: canonical extracted value `1909`.
- Clue 16: canonical extracted value `1958`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `digital_root(int_value(Clue 8) + int_value(Clue 14) + int_value(Clue 16))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_directions` args `{"destination": "Sheffield", "mode": "driving", "origin": "Giffnock"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 9: use the local map tool chain `maps_geocode` args `{"address": "United States campaigns in World War I"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 13: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Boston"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
