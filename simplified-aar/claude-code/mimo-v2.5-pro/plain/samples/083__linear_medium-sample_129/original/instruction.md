# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Netflix

## Riddle

1. Seek the pioneer of digital entertainment that started as a mail-based rental service; in which year did this journey commence?

2. There exists a video service crafted by a retail giant, which has donned its emblem since a notable year. What is that year?

3. Within the realm of a competitor's platform, the vastness of its reach is illustrated in a multitude of tongues. How many languages does this service embrace?

4. In that number, reveal the essence: what single-digit result surfaces when you distill it using the digital root?

5. A storied film studio has been a staple in the industry. In which year did it first step into the limelight of cinematic history?

6. Should you ponder the days spanned from the rise of a legendary video rental chain (beginning on October 19, 1985) until the future date of March 17, 2026, how many days will you count?

7. Take the number of days you've just discovered, and unveil its hidden form by reversing its digits. What new number emerges?

8. A quaint town in California hosts a narrative drenched in streaming history. How many languages represent this locale in digital literature?

9. Now, behold the terrain of this town; how high does it ascend above the sea?

10. Calculate the absolute difference between the year from clue 1 and the value from clue 8, then reduce your result modulo 10. What is the final single-digit treasure that awaits?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Netflix` and extract `start year of the 'Launch as a mail-based rental business (1997–2006)' subsection`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Amazon_Prime_Video` and extract `the year Prime Video's logo has been used since (infobox caption)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Apple_TV_(streaming_service)` and extract `the number of languages the article is available in (as shown near top)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Metro-Goldwyn-Mayer` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Los_Gatos,_California` and extract `the number of languages listed for this article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1997`.
- Clue 2: canonical extracted value `"2024"`.
- Clue 3: canonical extracted value `41`.
- Clue 5: canonical extracted value `17`.
- Clue 8: canonical extracted value `56`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 10: compute `abs(int_value(Clue 1) - int_value(Clue 8)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 9: use the local map tool chain `maps_geocode` args `{"address": "Los Gatos, California"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
