# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Applied_Materials

## Riddle

1. Seek the entry for a pioneer in semiconductor machinery, founded in what year? 

2. A time of digital revolution spread across many tongues; how many languages do you find at the top of this historical page?

3. Where does a well-known tech city lay its roots? Uncover the geographical coordinates listed there.

4. An organization that ensures success in endeavors; how many languages are linked atop its page?

5. Track down the traveler reviews for universal project administration — how many stars do they give it?

6. Within the realm of factory innovation, how many languages celebrate this foundational term?

7. The feedback for manufacturing enterprises glimmers; what star rating accompanies this descriptor?

8. Focus on an electric vehicle maker, what month and year marked its inception?

9. Who reigns over the company that enhances the automotive market in its region, and what stake does it hold?

10. From the owner revealed in your quest, how many vowels compose their name?

11. Seek the origins of a major engineering name; in what year did this powerhouse unfold its story?

12. Another giant in technology arose; what establishment year marks this company's genesis?

13. Within the fascinating field of advanced computational science, how many languages expand its reach?

14. From your previous numerical discovery, reverse those digits — what new number do they form?

15. A genius in the world of game theory; how many divisions spring from his early chapters in life?

16. Know the count of the family members belonging to the influential scientist, Arthur; how many children does he have?

17. In Europe’s esteemed educational institutions, how many subsections are found under governance at this renowned college?

18. Adding up the digits mentioned might reveal a secret; what do they sum to?

19. The young politician known for his advocacy; how many years old is he according to the text?

20. If you turn back the hands of time and reverse his age, what number emerges from the depths of his digits?

21. A legal framework that shapes market fairness; identify the section of its foundational act that combats price manipulation.

22. In the context of law, what elevation do its discussions dwell upon?

23. Nearby this legislative landmark, how many libraries extend their knowledge to the community?

24. Add the height discovered in clue 22 to the count of libraries in clue 23; what is the absolute difference?

25. Now, consider the first letter of the legal act’s name — what is its position in the alphabet?

26. In the city of ancient splendor, how high does its terrain rise above sea level?

27. What is the sum of the distinct prime numbers that can be found among the factors of this elevation?

28. A chilly measurement transformed; what is the Fahrenheit increase for 6 degrees Celsius?

29. In the Texan plains, count how many museums invite curiosity near this coordinates threshold.

30. Finally, compute the final stages of your quest: what is (clue 7 + clue 20 + clue 23 + clue 27) mod 10? The answer will reveal a single digit.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Applied_Materials` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Information_Age` and extract `the number of languages listed in the language links at the top of the article`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Palo_Alto` and extract `the coordinates listed in the infobox (field: 'Coordinates')`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Project_management` and extract `the number of languages listed at the top of the article`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Manufacturing_company` and extract `the number of languages the article is available in`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/BYD_Company` and extract `the company's founding month and year`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Toyota_Motor_China` and extract `the owner of Toyota Motor (China) Investment Co., Ltd. and its ownership percentage as shown in the infobox`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Hitachi` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Siemens` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Quantum_computing` and extract `the number of languages indicated at the top of the article`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Demis_Hassabis` and extract `the number of subsections under 'Early life and education' in the table of contents`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Arthur_D._Levinson` and extract `number of children Arthur D. Levinson has`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Imperial_College_London` and extract `the number of subsections listed under the Organisation and administration section in the Contents`.
- Clue 19: fetch `https://en.wikipedia.org/wiki/Ro_Khanna` and extract `Ro Khanna's age as shown in the article`.
- Clue 21: fetch `https://en.wikipedia.org/wiki/United_States_antitrust_law` and extract `which section of the Sherman Act prohibits price fixing and the operation of cartels`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `10`.
- Clue 2: canonical extracted value `49`.
- Clue 3: canonical extracted value `"37.42917, -122.13806"`.
- Clue 4: canonical extracted value `58`.
- Clue 6: canonical extracted value `93`.
- Clue 8: canonical extracted value `"February 1995"`.
- Clue 9: canonical extracted value `"Toyota Motor Corporation (100%)"`.
- Clue 11: canonical extracted value `1910`.
- Clue 12: canonical extracted value `1`.
- Clue 13: canonical extracted value `41`.
- Clue 15: canonical extracted value `2`.
- Clue 16: canonical extracted value `2`.
- Clue 17: canonical extracted value `6`.
- Clue 19: canonical extracted value `49`.
- Clue 21: canonical extracted value `"Section 1"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 30: compute `(int_value(Clue 7) + int_value(Clue 20) + int_value(Clue 23) + int_value(Clue 27)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 5: use the local map tool chain `maps_search_places` args `{"query": "Project management"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "Manufacturing company"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 22: use the local map tool chain `maps_geocode` args `{"address": "United States antitrust law"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 23: use the local map tool chain `maps_search_places` args `{"query": "libraries near United States antitrust law"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 26: use the local map tool chain `maps_geocode` args `{"address": "Xi'an, China"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 29: use the local map tool chain `maps_search_places` args `{"query": "museums near 27.52361"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
