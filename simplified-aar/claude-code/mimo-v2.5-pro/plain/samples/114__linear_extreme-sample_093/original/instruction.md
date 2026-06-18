# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Laudomia_Bonanni

## Riddle

1. Seek the Italian novelist famed for her compassionate sketches of marginal lives and read the Biography section: in what year did she publish her first collection of short fiction (Storie tragiche della montagna)?

2. Now convert the year you just found into base two and count how many 1s appear in that binary form.

3. Track down the historical Irish republican organization active in the mid-20th century (follow the link labeled "Article" on the previous page): which regions are listed as areas of activity in its summary?

4. Discover the ambush page linked from that organisation's article and report how many members of the republican group were killed in that engagement according to the casualties line.

5. There exists a page covering the initial insurgency phase of the Syrian conflict; according to its introductory summary or sidebar, on what date did that phase begin?

6. If you follow the link from that page to the well-known 2011 uprising event in Daraa, specify the location given for that siege.

7. What was the tally of government soldiers reported killed in the 2012 operation around Homs, as listed in the casualties section of that offensive's article?

8. Pinpoint the driving time, in minutes, between the town of Talkalakh and the site of the northern Irish ambush you visited earlier.

9. The 2012 clash near Idlib lists a location in its summary — name the city, the governorate, and the country shown there.

10. What is the alphabetical position (A=1, B=2, ...) of the first letter of the location you obtained in the previous clue?

11. Consult geographic elevation data for the site of the engagement near Saraqib and report the elevation above sea level in metres.

12. The Syrian rebel coalition whose article lists "Member groups" contains a roster; how many top-level member groups are enumerated in that section?

13. Using a places search around Latakia, count how many temples are returned as being near the city in that query.

14. Write the number you just counted as a Roman numeral and tell how many characters that Roman numeral contains.

15. A Southern rebel formation's article names regions where it is active; how many distinct active regions are listed in its summary box or opening description?

16. For the coastal siege at Baniyas on 2011-07-29, obtain the recorded sunshine duration for that date and give the value in seconds.

17. Convert the sunshine-seconds value from the previous clue into binary and count the number of 1-bits present.

18. The confederation of Syrian tribal rebel formations whose English name refers to the concepts of "free" and "tribes" lists constituent formations under "Member groups" — how many groups appear as top-level entries there?

19. Find the elevation (above sea level, in metres) associated with the Wikipedia article that surveys transport in the East African country whose capital is Addis Ababa by querying the location tied to that topic.

20. Take the elevation number from Clue 19 and state its largest prime factor.

21. (Quick conversion) Change 8 kilometres into miles using the usual factor and report the integer part of the result.

22. Compute the final single digit by evaluating: abs(clue 1 - clue 16) % 10 — the result should be a single digit between 0 and 9.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Laudomia_Bonanni` and extract `Year Bonanni published her first collection of fiction (Storie tragiche della montagna)`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Irish_Republican_Army_(1922%E2%80%931969)` and extract `the active regions listed in the infobox`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Loughgall_ambush` and extract `the number of IRA killed in the ambush (Casualties and losses)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Early_insurgency_phase_of_the_Syrian_civil_war` and extract `start date of the phase as listed in the infobox`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Siege_of_Daraa` and extract `the location of the siege`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/2012_Homs_offensive` and extract `the number of government soldiers killed (as given in Casualties and losses)`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Battle_of_Idlib_(2012)` and extract `the location of the battle as given in the infobox (city, governorate, country)`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/National_Front_for_the_Liberation_of_Syria` and extract `the number of member groups listed in the 'Member groups' section (top-level entries)`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Southern_Front_(Syrian_rebel_group)` and extract `the number of active regions listed in the infobox`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Army_of_Free_Tribes` and extract `the number of groups listed in the Member groups section`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1927`.
- Clue 3: canonical extracted value `"Ireland United Kingdom"`.
- Clue 4: canonical extracted value `8`.
- Clue 5: canonical extracted value `"29 July 2011"`.
- Clue 6: canonical extracted value `"Daraa, Syria"`.
- Clue 7: canonical extracted value `38`.
- Clue 9: canonical extracted value `"Idlib city, Idlib Governorate, Syria"`.
- Clue 12: canonical extracted value `36`.
- Clue 15: canonical extracted value `4`.
- Clue 18: canonical extracted value `29`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `abs(int_value(Clue 1) - int_value(Clue 16)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 8: use the local map tool chain `maps_directions` args `{"destination": "Loughgall ambush", "mode": "driving", "origin": "Talkalakh"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 11: use the local map tool chain `maps_geocode` args `{"address": "Battle of Saraqib"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 13: use the local map tool chain `maps_search_places` args `{"query": "temples near Ba'athist Syria Latakia"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 16: use the local map tool chain `maps_geocode` args `{"address": "Baniyas"}` -> `coords`; then `weather_historical` args `{"__from_previous": "coords", "end_date": "2011-07-29", "select": ["daily.sunshine_duration[0]"], "start_date": "2011-07-29"}` -> `sunshine`. Use the final `sunshine` value as this clue's number.
- Clue 19: use the local map tool chain `maps_geocode` args `{"address": "Transport in Ethiopia"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
