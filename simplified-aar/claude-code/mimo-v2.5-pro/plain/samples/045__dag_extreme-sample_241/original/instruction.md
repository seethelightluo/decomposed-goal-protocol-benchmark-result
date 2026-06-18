# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Gwendolen_Sergant

## Riddle

1. Seek the woman whose tireless public service inspired many — how old was she at the time of her passing?

2. A First Lady known for her candor and advocacy thrives in the hearts of many nations. In how many languages can her story be read?

3. The legal warrior who fought for equality stands tall in history. Count the multitude of languages that celebrate her legacy.

4. In your previous count, what is the sum of its digits? 

5. The current trailblazer ascending to the Vice Presidency can be found in many tongues — how many?

6. What is the total number of sections outlining the narrative of a former president’s life and impact?

7. From the sections you just counted, determine what the largest prime factor is. 

8. Scholars of this nation can share knowledge in many languages. How many weave their voices into the tapestry of leadership here?

9. If the historical document declaring freedom from oppression traveled 123 kilometers, how far would it be in miles? 

10. An influential politician who shaped the nation’s discourse has his history narrated in several languages. Count them.

11. From the previous figure, what is the next prime number that follows?

12. A chapter of remorse recounts the tragic toll of forced displacement on a populace. What was the lowest estimated death count listed?

13. The legislative body located at a specific address also speaks many languages — how many?

14. How high does the ground sit at the site of the legislative body you just explored? 

15. How many universities thrive in the vicinity of this legislative hub?

16. Combine the elevation from clue 14 and the nearby university count from clue 15. What is the absolute difference between them? 

17. In the last count, find the digital root, zooming down to a single digit.

18. Leaders chosen by the people have their stories told in numerous languages. What number represents that diversity?

19. Upon ascending the heights of the nation, how far does this history stand above sea level?

20. Works of political thought emerge in many tongues. What is the count of languages that embrace this realm of ideas?

21. Reverse the digits from what you uncovered in clue 20. What do you see before you? 

22. In the era of uncertainty, how many feet would 53 meters translate to?

23. If you ascend 15 meters, how many feet would you reach? 

24. Amidst the greenery near a bustling station, how many parks exist for the community?

25. Compute the absolute difference between the elevation in clue 14 and the height from clue 22, then take it modulo 10 to reveal your single-digit answer!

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
- Clue 18: fetch `https://en.wikipedia.org/wiki/Governor_(United_States)` and extract `the number of languages listed in the article's language links`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/Political_theory` and extract `the number of languages listed at the top of the article`.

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
- Clue 18: canonical extracted value `21`.
- Clue 20: canonical extracted value `81`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 25: compute `abs(int_value(Clue 14) - int_value(Clue 22)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 14: use the local map tool chain `maps_geocode` args `{"address": "114th United States Congress"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 15: use the local map tool chain `maps_search_places` args `{"query": "universities near 114th United States Congress"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 19: use the local map tool chain `maps_geocode` args `{"address": "History of China"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 24: use the local map tool chain `maps_search_places` args `{"query": "parks near Richmond"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
