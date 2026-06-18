# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/MongoDB_Inc.

## Riddle

1. Seek the tech giant known for its JSON-based database structure; in which year did it begin its journey?

2. A digital realm exists where programming lexicons are defined. How many languages do you find listed near the beginning?

3. Traverse to the world of web structure and design — how many dialects are available in that HTML page of codes?

4. Now, distill that number down through the ages: what is the single-digit essence of your discovery from clue 3?

5. Explore the vibrant history of musical genres in a rich cultural tapestry. What diversities are enumerated in the categories found in this genre's section?

6. As you reflect on those choices, envision them as Roman numerals; what is the total character count in this ancient form?

7. From here, turn to the ballad of a legendary musician whose songs echo across cultures. How many languages celebrate his artistry?

8. Be mindful: convert that tribute into Roman numerals. How many characters does it require to convey his name in this enduring script?

9. In a country seeking justice, consider a movement that spanned years — how many subsections exist beneath the section discussing its economic and social conditions?

10. Shift your gaze towards a notable politician. In her narrative, what is the count of subsections about her political influence and protégés?

11. Revel in the ideals of liberty and individual rights. How many linguistic forms is this philosophy available in at the start of its discourse?

12. For your next adventure, seek the heights at which a symbol of freedom stands in New York Harbor. How high does Liberty Island rise above the sea?

13. Nearby lies a green expanse where higher learning flourishes. Can you count the number of universities nestled in proximity to this iconic park?

14. Connect the bridges to urban life! How long, in minutes, would the journey be if you traversed from the famous span to a notable plaza in Manhattan?

15. A tower’s legacy rises among the city’s skyline. What star rating do visitors bestow upon its vibrant vicinity at Fulton Street?

16. A place full of diverse life forms, what elevation do you find written in the summary of this borough known for both parks and people?

17. Ascend from Earth to the skies above Queens; what is the height listed on the map tracing its landmarks?

18. Nearby, countless visitors find rest in hospitality — how many hotels await their arrival around this borough?

19. As a final balancing act, combine the heights of Queens with the shelters of hospitality; what difference arises when you measure their absolute worth?

20. Lastly, reflect again on the height you found earlier. When expressed as Roman numerals, how many characters does it take to encapsulate the essence of your finding?

21. Journey to the island of solitude and self-governance. What is the elevation that marks its peak?

22. Compute the singular truth from your previous adventures: digital_root(1 + 0 + 4) using the insights from clues 9, 15, and 19. What single digit will you reveal?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/MongoDB_Inc.` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Glossary_of_computer_science` and extract `the number of languages listed in the language links section near the top of the page`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/HTML` and extract `the number of languages the article is available in (shown at the top)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/African-American_music` and extract `the number of music genres listed in the 'Genres' list in the series box`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Bruce_Springsteen` and extract `the number of languages in which the article is available (the "90 languages" indicator)`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Civil_rights_movement_(1865%E2%80%931896)` and extract `the number of subsections under Economic and social conditions`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Elizabeth_Warren` and extract `the number of subsections under Political influence and protégés`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Libertarianism` and extract `the number of language editions listed at the top of the article`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Queens` and extract `the elevation listed in the infobox (field: 'Highest elevation [[1]](#cite_note-Eisenstadt_2005-1)')`.
- Clue 21: fetch `https://en.wikipedia.org/wiki/Staten_Island` and extract `the elevation listed in the infobox (field: 'Highest elevation')`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `2007`.
- Clue 2: canonical extracted value `2`.
- Clue 3: canonical extracted value `140`.
- Clue 5: canonical extracted value `12`.
- Clue 7: canonical extracted value `90`.
- Clue 9: canonical extracted value `1`.
- Clue 10: canonical extracted value `3`.
- Clue 11: canonical extracted value `81`.
- Clue 16: canonical extracted value `258.2`.
- Clue 21: canonical extracted value `401`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `digital_root(int_value(Clue 9) + int_value(Clue 15) + int_value(Clue 19))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 12: use the local map tool chain `maps_geocode` args `{"address": "Liberty Island New York City"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 13: use the local map tool chain `maps_search_places` args `{"query": "universities near Manhattan"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 14: use the local map tool chain `maps_directions` args `{"destination": "Paramount Plaza New York City", "mode": "driving", "origin": "Brooklyn Bridge"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 15: use the local map tool chain `maps_search_places` args `{"query": "285 Fulton Street \"Fulton Street (Manhattan)\") Manhattan"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 17: use the local map tool chain `maps_geocode` args `{"address": "Queens"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 18: use the local map tool chain `maps_search_places` args `{"query": "hotels near Queens"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
