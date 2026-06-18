# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Judo_at_the_2012_Summer_Paralympics_–_Women's_52_kg

## Riddle

1. In the realm of competition, a courageous woman overcame challenges in judo and earned glittering gold in London. Who led the charge in the 52 kg division?

2. Seek out the uniformity among North American sports where teams don distinct third options for their attire. How many leagues embrace this colorful alternate?

3. What grand event, showcasing the art of combat in its many forms, was celebrated with multiple disciplines in a notable year? Count the multitude of events that graced the 1991 edition.

4. Delve into the sum of your last answer's digits; this will unveil a hidden number to continue your quest.

5. Next, discover the variety of languages that express the martial prowess of a particular style — how many tongues are spoken at the start of this article?

6. Investigate the heights of Changquan, that pushes upwards into the sky. What is its elevation measured in meters above sea level?

7. As you explore the surrounding region of Changquan, count the medical facilities available nearby. How many hospitals can you find there?

8. To heighten your understanding of the realm around Changquan, compute the absolute difference between its elevation from clue 6 and the hospital count from clue 7.

9. Take the figure representing languages from clue 5 and translate it into Roman numerals. Upon doing so, how many characters arise?

10. Venture now to where a famous writer's home resides, specifically at a crossing in Cross Plains. What is the elevation at this notable junction?

11. At a venue that hosts exhilarating events, find out the infobox stat revealing how many spectators can enjoy live performances in the seating area. What is that number?

12. Journey onward to the German shipping company that once ruled the seas. How high is the structure bearing the weight of 13 meters, when you convert it to feet?

13. Among the factors of that figure from clue 12, seek the largest prime. What value do you uncover?

14. Reflect upon the spirit of competition — how many athletes waved the German flag at the London Games in 2012?

15. Join the ranks of Indian railways where a particular express travels great lengths. Convert a span of 20,500 meters into feet — how many feet does that amount to?

16. In the land of the rising sun during the Paralympics, what number represented those athletes who competed for Japan? 

17. High above the surface of Uruguay's land, what is the elevation that clusters these people together?

18. For the last exploration into the realm of numbers, expose the largest prime factor that rests upon the elevation value discovered in clue 17.

19. From the vast expanse of competitors, how many representatives bore the colors of Russia in the 2012 Games?

20. Examine a standard measurement of warmth — what is the Fahrenheit-scale offset found when transforming 23 degrees Celsius?

21. Finally, journey to the French contingent from the London Games — how many athletes committed themselves to compete under the tricolor?

22. Reflect back on clue 21, and reverse the digits of that figure you discovered. What number emerges from this transformation?

23. Returning to the valiant effort of a specific distance that matches 13 meters but now in yards, what figure emerges from this conversion?

24. The last step in your mathematical journey involves taking the digital root of the value you uncovered from clue 23. What final single-digit result do you achieve?

25. To complete your quest, you'll want to reach the grand conclusion by calculating the absolute value of the difference between the results from clues 5 and 20, 21, and 24, and then apply modulo 10. What single digit do you arrive at?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Judo_at_the_2012_Summer_Paralympics_–_Women's_52_kg` and extract `the gold medalist`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Alternate_jersey` and extract `the number of major professional sports leagues in the United States and Canada that use third-choice jerseys or uniforms`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/World_Wushu_Championships` and extract `the number of events in the 1991 edition (Editions table)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Changquan` and extract `the number of languages listed at the top of the article`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/XL_Center` and extract `the concert seating capacity listed in the infobox`.
- Clue 14: fetch `https://en.wikipedia.org/wiki/Germany_at_the_2012_Summer_Paralympics` and extract `the total number of German competitors at the 2012 Summer Paralympics`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Japan_at_the_2012_Summer_Paralympics` and extract `the number of competitors in Japan's team`.
- Clue 19: fetch `https://en.wikipedia.org/wiki/Russia_at_the_2012_Summer_Paralympics` and extract `the number of competitors sent by Russia`.
- Clue 21: fetch `https://en.wikipedia.org/wiki/France_at_the_2012_Summer_Paralympics` and extract `the number of competitors France sent to the 2012 Summer Paralympics`.
- Clue 25: fetch `https://en.wikipedia.org/wiki/Turkey_at_the_2012_Summer_Paralympics` and extract `the number of competitors Turkey sent to the 2012 Summer Paralympics`.
- Clue 27: fetch `https://en.wikipedia.org/wiki/Sim_racing` and extract `the number of language editions listed at the top of the article`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"Ramona Brussig"`.
- Clue 2: canonical extracted value `5`.
- Clue 3: canonical extracted value `23`.
- Clue 5: canonical extracted value `13`.
- Clue 11: canonical extracted value `20500`.
- Clue 14: canonical extracted value `150`.
- Clue 16: canonical extracted value `116`.
- Clue 19: canonical extracted value `182`.
- Clue 21: canonical extracted value `164`.
- Clue 25: canonical extracted value `69`.
- Clue 27: canonical extracted value `17`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 28: compute `abs(int_value(Clue 5) - int_value(Clue 20)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Changquan"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "hospitals near Changquan"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 10: use the local map tool chain `maps_geocode` args `{"address": "Jct Fourth St (SH 36) and Ave. J Cross Plains"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 17: use the local map tool chain `maps_geocode` args `{"address": "Uruguayans"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
