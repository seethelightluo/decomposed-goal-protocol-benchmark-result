# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Gwendolen_Sergant

## Riddle

Here is the revised riddle with the specified clues rewritten:

1. Seek the obituary-style opening of the page about the notable woman known for her work in literature and remember her age at the time of her passing.

2. Track down the woman who served as First Lady from 1974 to 1977 and note how many language editions that article lists near its top.

3. Unearth the Supreme Court justice who served from 1993 until 2020 by following the surname link on the previous page, then record how many language editions appear under that article's title.

4. There exists a simple test to apply to the number you just found: add together its digits and write down the resulting sum.

5. What vice-presidential biography begins in 2021 and ends in 2025? On that page, count how many language editions are listed beneath the article title.

6. If you follow the link labeled with the president’s familiar first name on the previous page, you'll arrive at the chief executive who served from 1993 to 2001; count the top-level entries shown in that article's contents.

7. What is the largest prime number that divides evenly into the count you just recorded? Find that prime and keep it.

8. The broad article about the nation's chief executive office holds its own language tally; read how many language editions are available there.

9. Visit the page for the 1776 American founding document and convert 123 kilometres into miles — record the integer miles value.

10. A vice-president from 1825 to 1832 has a dedicated article; discover how many language editions are linked at the top of that page.

11. Find the smallest prime number that is strictly greater than the figure you just obtained.

12. A grim early 19th‑century domestic policy page lists estimates of fatalities; note the lowest estimate of deaths presented there.

13. Look up the article covering the 2015–2017 legislative term of the United States and count how many language editions are linked for that Congress entry.

14. Reduce the number you just found to a single digit by iteratively summing its digits until only one digit remains; write down that digital root.

15. The general article about the executive leaders of the states across the nation displays its language count near the top — how many language editions does it have?

16. How high above sea level is the place associated with the general history-of-China article? Record the elevation in metres.

17. Seek the article on the study of ideas about government and power, and note how many language editions are listed for that entry.

18. Take the number from the previous clue and reverse its digits to form a new number; record that reversal.

19. Convert a vertical measurement of 53 metres into feet and keep the integer feet result.

20. Convert 15 metres into feet and record the resulting integer value.

21. How many parks are returned when searching for parks near Richmond? Count and note that number.

22. At last combine your discoveries: compute abs((clue 9 + clue 16) - (clue 11 + clue 21)) % 10 and report the single-digit result (0–9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Gwendolen_Sergant` and extract `age at death (as stated)`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Betty_Ford` and extract `the number of languages in which the article is available (as shown near the top of the page)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Ruth_Bader_Ginsburg` and extract `the number of language links listed under the article title`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Kamala_Harris` and extract `the number of languages the article is available in (as shown under the title)`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Bill_Clinton` and extract `the number of top-level sections listed in the table of contents`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/U.S._President` and extract `the number of languages the article is available in (displayed under the title)`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/John_C._Calhoun` and extract `the number of languages listed at the top of the article`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Indian_removal` and extract `the deaths (lowest estimate) listed in the infobox`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/114th_United_States_Congress` and extract `the number of languages listed in the interlanguage links area`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Governor_(United_States)` and extract `the number of languages listed in the article's language links`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Political_theory` and extract `the number of languages listed at the top of the article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `53`.
- Clue 2: canonical extracted value `63`.
- Clue 3: canonical extracted value `71`.
- Clue 5: canonical extracted value `161`.
- Clue 6: canonical extracted value `15`.
- Clue 8: canonical extracted value `123`.
- Clue 10: canonical extracted value `65`.
- Clue 12: canonical extracted value `8000`.
- Clue 13: canonical extracted value `14`.
- Clue 15: canonical extracted value `21`.
- Clue 17: canonical extracted value `81`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `abs(int_value(Clue 9) - int_value(Clue 11)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 16: use the local map tool chain `maps_geocode` args `{"address": "History of China"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 21: use the local map tool chain `maps_search_places` args `{"query": "parks near Richmond"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
