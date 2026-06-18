# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/The_Vanguard_Years_(Doc_Watson_album)

## Riddle

1. Seek the compilation that blends idyllic harmonies of folk with a note of modernity. What record label stands behind this collection?

2. If you count the letters that sing in the label's name, how many vowels harmonize there?

3. Journey to the story of a legend whose melodies crossed borders—how many languages celebrate this artist's legacy in the introduction?

4. Discover a page that explores a rich heritage. Within its bounds, how many languages weave their way through the text?

5. What heights does the ground claim for its own in relation to this illustrious heritage?

6. For those curious travelers, what star rating do patrons give to this page about such a significant cultural legacy?

7. Add together the elevation from clue 5 and the rating found in clue 6, then find the absolute difference.

8. Spend some time no longer—what stars do visitors bestow upon the cultural narrative told in clue 4?

9. By flipping the digits of the number you unearthed in clue 4, what new figure do you reveal?

10. In a national framework, what altitudes are marked at the institution overseeing civic participation in elections?

11. A buried history awaits: discover the year this notable political figure first stepped into the light.

12. From his personal struggles chronicled under the surface, how many sections detail the trials of substance use?

13. How many parks can be discovered nearby the transit hub named after a royal city?

14. Take a moment to reckon with the number from clue 13: how many divisors does it have?

15. What year heralded the emergence of a rap icon known for his dancing prowess?

16. Delve into the binary: a numeric representation of the starting year marks how many 1-bits?

17. Explore an age where bytes began to reign supreme. What number identifies the archival version of this tale?

18. The exploration continues—how many languages bring this iconic free software to diverse communities?

19. What melodic sum emerges when you tally the digits in clue 18?

20. A cultural wave swept through the northern realm. In which decade did this sonic revolution occur?

21. What heights does the ground claim for this new chapter in music appreciation?

22. How many places of worship can be found amidst the sounds of popular melodies?

23. Now, merge the elevation from clue 21 with the count from clue 22 for a harmonious total.

24. In this tale, how many languages offer their version of a substance known for its ecstatic properties?

25. How many institutions dedicated to art and history can be found nearby this substance?

26. In a deep dive, how many divisions sub-section intertwine in the tale of dependency and its consequences?

27. Flashback to a brave politician—what year welcomed Harvey Milk into the world?

28. Focus on a memorable era; what years stand beneath the banner of a former president's administration?

29. If you were to convert 161 kilometers to miles, what rounded figure do you arrive at?

30. Finally, compute the digital root of (clue 5 + clue 25), for what single digit do you now hold?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/The_Vanguard_Years_(Doc_Watson_album)` and extract `the record label for the album`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Ray_Charles` and extract `the number of languages listed at the top of the article`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/African-American` and extract `the number of languages listed at the top of the page`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Yippie` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/The_Jimi_Hendrix_Experience` and extract `the number of subsections under Substance abuse and behavioral problems listed in the table of contents`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/MC_Hammer` and extract `the year MC Hammer began his years active (start year)`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Digital_Revolution` and extract `the oldid value in the Permanent link shown on the page`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Linux` and extract `the number of languages in which the article is available`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/Popular_music_in_Sweden` and extract `the decade when early rock and roll, country, and schlager infused the market`.
- Clue 24: fetch `https://en.wikipedia.org/wiki/MDMA` and extract `the number of language editions listed at the top of the page`.
- Clue 26: fetch `https://en.wikipedia.org/wiki/Benzodiazepine` and extract `the number of sub-subsections under 'Physical dependence, withdrawal, and post-withdrawal syndromes' (3.4.1–3.4.2)`.
- Clue 27: fetch `https://en.wikipedia.org/wiki/Harvey_Milk` and extract `Harvey Milk's year of birth`.
- Clue 28: fetch `https://en.wikipedia.org/wiki/Martin_Van_Buren` and extract `the years covered by the 'Jackson administration' section`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"Vanguard"`.
- Clue 3: canonical extracted value `86`.
- Clue 4: canonical extracted value `108`.
- Clue 11: canonical extracted value `31`.
- Clue 12: canonical extracted value `4`.
- Clue 15: canonical extracted value `1985`.
- Clue 17: canonical extracted value `1340087943`.
- Clue 18: canonical extracted value `161`.
- Clue 20: canonical extracted value `"1950s"`.
- Clue 24: canonical extracted value `66`.
- Clue 26: canonical extracted value `2`.
- Clue 27: canonical extracted value `1930`.
- Clue 28: canonical extracted value `"1829–1837"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 30: compute `digital_root(int_value(Clue 5) + int_value(Clue 25))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 5: use the local map tool chain `maps_geocode` args `{"address": "African-American"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 6: use the local map tool chain `maps_search_places` args `{"query": "African-American"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 8: use the local map tool chain `maps_search_places` args `{"query": "African-American"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 10: use the local map tool chain `maps_geocode` args `{"address": "United States Electoral College"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 13: use the local map tool chain `maps_search_places` args `{"query": "parks near Richmond"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 21: use the local map tool chain `maps_geocode` args `{"address": "Popular music in Sweden"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 22: use the local map tool chain `maps_search_places` args `{"query": "churches near Popular music in Sweden"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 25: use the local map tool chain `maps_search_places` args `{"query": "museums near MDMA"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
