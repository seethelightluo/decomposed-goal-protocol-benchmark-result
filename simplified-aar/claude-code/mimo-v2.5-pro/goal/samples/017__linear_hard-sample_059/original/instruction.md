# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Shane_Mortimer

## Riddle

1. Seek the activist whose page recounts protests against renewable projects; on that article, note how many individual wind farms are listed as targets of his campaigns, then follow the link labeled "Article" to continue.

2. There exists a simple transformation for the number you just found: write that number as a Roman numeral and count how many characters long that numeral is — that character count becomes clue 2.

3. What mid‑century cartoon studio, famous for characters like Popeye and Betty Boop, was reorganized under a new name after a major studio acquisition; read the page to discover the name it adopted and follow the link that leads to that successor.

4. If you arrive at the successor studio's entry, ask this of the place: how many restaurants are listed as being near that company's location? Count them — that total is clue 4.

5. The article whose opening mentions a roster including Mighty Mouse hides a founding year in its summary area; extract that year and keep it for the next step.

6. In 1929 a studio was established (or perhaps another year you found): take the founding year from clue 5 and compute how many positive divisors that integer has; the count of divisors is clue 6.

7. The animator's biography hands you a unit conversion puzzle — convert 1929 metres into whole feet (use the standard metres→feet factor and round down to an integer); record that number as clue 7.

8. One detail hides in the historical account of the major cartoon factory that spawned Looney Tunes (note the month and year when that studio was founded); those two pieces together form clue 8.

9. Which year did the companion, music‑driven cartoon series begin? Locate the year it first started and set that as clue 9.

10. Before moving on, take the year from clue 9 and reduce it to a single digit by iteratively summing its digits until one digit remains; that final digit is clue 10.

11. Search the veteran director’s biography (the one linked from the studio histories) and record the age at death shown in the article’s summary; that age is clue 11.

12. Now compute the total number of days between 1932‑01‑01 and 2026‑03‑16 inclusive of the span; the resulting day count is clue 12.

13. Find the entry for the company founded by that director and his partner; note the month and year when that company was established — this month+year pair is clue 13.

14. Convert 1929 kilometres into whole miles using the usual km→mi factor and drop any fractional part; the integer miles value is clue 14.

15. Take the whole‑mile number from clue 14 and reverse its digits to form a new integer; that reversed integer becomes clue 15.

16. Consult the modern manga/anime about anthropomorphic students and note how many collected tankōbon volumes were published in total; that volume count is clue 16.

17. Compute (clue 4 + clue 15) modulo 10 and report the result; the final answer is a single digit between 0 and 9.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Shane_Mortimer` and extract `The number of wind farms listed that he supported protests against`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Fleischer_Studios` and extract `the studio Fleischer Studios was renamed and reorganized as after acquisition by Paramount Pictures`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Terrytoons` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Warner_Bros._cartoons` and extract `the month and year Warner Bros. Cartoons was founded`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Merrie_Melodies` and extract `the year Merrie Melodies began`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Friz_Freleng` and extract `Friz Freleng's age at death as listed in the infobox`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/DePatie%E2%80%93Freleng_Enterprises` and extract `the month and year the company was founded`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Beastars` and extract `the total number of tankōbon volumes`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `4`.
- Clue 3: canonical extracted value `"Famous Studios"`.
- Clue 5: canonical extracted value `1929`.
- Clue 8: canonical extracted value `"June 1932"`.
- Clue 9: canonical extracted value `1931`.
- Clue 11: canonical extracted value `89`.
- Clue 13: canonical extracted value `"May 1963"`.
- Clue 16: canonical extracted value `22`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `(int_value(Clue 4) + int_value(Clue 15)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 4: use the local map tool chain `maps_search_places` args `{"query": "restaurants near United Productions of America"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
