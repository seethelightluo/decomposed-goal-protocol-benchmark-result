# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Ildikó_Pécsi

## Riddle

1. Seek the Hungarian actress whose luminous film credits include a tale of gold — when did this cinematic wonder grace the screen in her film about ‘The Man of Gold’?

2. What legendary comic actor burst onto the silver screen for the first time in 1965, marking the beginning of a beloved cinematic legacy?

3. In binary form, can you count how many 1s are present in the number of the year you just discovered?

4. Locate the comedic duo known for their timeless collaborations — how many films did they create together about a delightful journey titled "Karakattakkaran"?

5. Explore the life of a lyricist and poet, once celebrated for his powerful words. How many children are associated with his legacy?

6. If we ascend to the heights of where this poet lived, how elevated is that ground above the sea?

7. In close proximity to this poet’s dwelling, how many libraries can find a home?

8. Take the absolute difference between the elevation discovered in clue 6 and the number of libraries from clue 7 to uncover the next number on our journey.

9. Turn the page to the melodies of a singer who has received numerous accolades; how many National Film Awards for Best Female Playback Singer has she earned?

10. To deepen your exploration, calculate the digital root of the number you uncovered in clue 9 — how many resonates in this single digit?

11. Shift your focus to a renowned playback singer. What age did he reach before passing into memory?

12. What is the sum of the digits that make up the age you just found? 

13. Turn your attention to the distinguished awards honoring cinema; how many regional languages started receiving accolades from the second ceremony of these awards?

14. In a place so vibrant, where do the demographics place us? What is the elevation of this locale?

15. Delve into the world of hidden artistry; how many languages is the page of this concealed musical format available in?

16. Imagine a world where double albums roam; what distance is equivalent to five kilometers, when measured in miles?

17. Traveling through time, what number of languages can you find listed at the start of the entry about the decline of a musical format?

18. Seek out the digital evaluation of this format’s reputation — what score does Google bestow upon it?

19. Calculate the digital root of the value derived from clue 17 — how does this single digit reflect in your quest?

20. As we now convert heights to reach new dimensions, how many feet are there in seven meters?

21. In your final act, uncover the running time of a film that chronicles the internal journey of a well-known songstress. How long does it last, in minutes?

22. To finalize your scavenger hunt, compute the digital root of the sum of the year from clue 2 and the elevation from clue 14 — what single digit remains?

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Ildik%C3%B3_P%C3%A9csi` and extract `the year listed for the film 'The Man of Gold' in the Selected filmography`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Nagesh` and extract `the year Nagesh got his first film break`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Goundamani` and extract `number of films Goundamani and Senthil had together by Karakattakkaran`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Vaali_(poet)` and extract `How many children are listed for Vaali in the infobox?`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/P._Susheela` and extract `number of National Film Awards for Best Female Playback Singer received`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/T._M._Soundararajan` and extract `age at death (as stated)`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/National_Film_Award_for_Best_Feature_Film_in_Tamil` and extract `the number of regional languages for which awards started from the 2nd National Film Awards`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Hidden_track` and extract `the number of languages the article is available in (as shown near the top of the page)`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Death_of_the_album` and extract `the number of languages listed at the top of the article`.
- Clue 21: fetch `https://en.wikipedia.org/wiki/Selena_Gomez:_My_Mind_%26_Me` and extract `the film's running time in minutes`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1962`.
- Clue 2: canonical extracted value `1958`.
- Clue 4: canonical extracted value `100`.
- Clue 5: canonical extracted value `1`.
- Clue 9: canonical extracted value `5`.
- Clue 11: canonical extracted value `91`.
- Clue 13: canonical extracted value `7`.
- Clue 15: canonical extracted value `21`.
- Clue 17: canonical extracted value `4`.
- Clue 21: canonical extracted value `95`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `digital_root(int_value(Clue 2) + int_value(Clue 14))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 6: use the local map tool chain `maps_geocode` args `{"address": "Vaali"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "libraries near Vaali"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 14: use the local map tool chain `maps_geocode` args `{"address": "Demographics of Kuwait"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 18: use the local map tool chain `maps_search_places` args `{"query": "Death of the album"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.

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
