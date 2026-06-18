# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Toyota

## Riddle

Here is the corrected riddle:

1. Seek the Wikipedia page for a renowned Japanese automotive manufacturer known for its reliability and practicality; on that page find the year the company was established (the founding year shown in the infobox) and write it down, then follow the link that leads to the luxury vehicle line associated with this manufacturer.

2. There exists a page whose opening line names the luxury car brand owned by a prominent Japanese automaker; from that article’s infobox extract the year it was founded and keep that number, then click the link that takes you to the article about organizations involved with motor vehicles.

3. How many language editions list the article about organizations involved with motor vehicles? Record that language-count, then look up the Wikipedia entry for the nation that sits between the Black Sea and the Caucasus.

4. If you convert a straight length of 28 meters into yards, what whole-number value results (use the integer part if the conversion is fractional)? After performing that conversion, proceed to the Wikipedia entry describing cars powered primarily by electric motors.

5. The page explaining vehicles driven mostly or entirely by electricity presents a set of language links at its top—what is the number of those language editions? Note this figure carefully; it will be transformed next.

6. Now take the numeric answer you obtained in clue 5 and add its digits together to yield a single summed number — that digit-sum is your next recorded value for the trail.

7. Near the city located at approximately latitude 37.9575 in California’s Central Valley, use a map search to count how many temples appear nearby; the count of temples becomes the following clue value.

8. One American Class I freight railroad’s article states the total length of its network in the infobox—discover that stated length (as a plain number) and keep it safe, since you will perform an arithmetic operation on it shortly.

9. Next, compute how many positive divisors (including 1 and the number itself) the length from clue 8 has; the resulting divisor-count is the numeric outcome you should record here.

10. Finally, compute the value of (clue 2 + clue 4 + clue 8) modulo 10 and report the result — the answer must be a single digit between 0 and 9.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Toyota` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Lexus` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Automotive_industry` and extract `the number of languages the article is available in`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Electric_vehicle` and extract `the number of languages listed at the top of the article`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/BNSF_Railway` and extract `the length listed in the infobox (field: 'Length')`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `28`.
- Clue 2: canonical extracted value `1989`.
- Clue 3: canonical extracted value `62`.
- Clue 5: canonical extracted value `49`.
- Clue 8: canonical extracted value `33400`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 10: compute `(int_value(Clue 2) + int_value(Clue 4) + int_value(Clue 8)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "temples near 37.9575"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
