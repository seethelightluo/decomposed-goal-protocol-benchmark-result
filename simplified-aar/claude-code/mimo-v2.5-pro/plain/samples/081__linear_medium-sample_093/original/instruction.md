# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/AT2_mine

## Riddle

1. Unearth the explosive device designed for anti-tank warfare, then seek its mass as weighed in the specifications. 

2. From the name you just uncovered, how many vowels can you discover hidden among its letters? 

3. In a place known for storing artillery, glance at the top of the page—how many languages echo the reach of this vital military structure? 

4. Reflect on the number found in clue 3, then consider how many divisors it contains—this will reveal what resides in its depths. 

5. Seek the heavy artillery piece that fires a 9.2-inch shell and convert 13 degrees Celsius into the Fahrenheit scale—what offset does this yield? 

6. In the annals of a regiment's journey, how many brave souls set sail from Durban to Egypt aboard a vessel named the SS Plassy? 

7. As you ponder the valiant corps, what Google rating do they garner in the eyes of those who remember their legacy? 

8. Steer your focus to the naval force that ruled the Mediterranean—until what year did this fleet stand guard over the waters? 

9. Before you bid farewell to a chapter in history, discover the class and type of the submarine known as U-557—what title adorns this submersible? 

10. Now, take the vowel count from clue 2 and add it to the number of languages from clue 3, then compute the result of that sum modulated by 10. What single digit emerges?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/AT2_mine` and extract `the mass of the AT2 mine as given in the Specifications`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Magazine_(artillery)` and extract `the number of languages listed next to the article title`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Highland_Light_Infantry` and extract `the number of men in the battalion who left Durban for Egypt on the SS Plassy`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/British_Mediterranean_Fleet` and extract `the year the Fleet remained in existence until`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/German_submarine_U-557` and extract `the class and type of U-557`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"2.22 kilograms (4.9 lb)"`.
- Clue 3: canonical extracted value `13`.
- Clue 6: canonical extracted value `700`.
- Clue 8: canonical extracted value `1967`.
- Clue 9: canonical extracted value `"Type VIIC"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 10: compute `(int_value(Clue 2) + int_value(Clue 3)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "Highland Light Infantry"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.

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
