# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Big_Painting_No._6

## Riddle

1. Seek the pop artist behind a grand canvas filled with action and emotion, famously known as Big Painting No. 6.

2. The comic-inspired masterpiece has found a home in a lofty structure on the Thames — what site embraces this iconic work?

3. What is the elevation above sea level of this renowned museum, where art and culture intertwine in the heart of London?

4. Survey the opinions of visitors — how many stars do they grant to this celebrated gallery, reflecting their artistic journeys?

5. Now, discern the contrast: what is the absolute difference between the rating recorded in the previous clue and the elevation of this landmark from clue three?

6. Reflect on the locale's title from clue two. What position does its initial letter occupy in the English alphabet?

7. In the realm of pop art, another painting depicts a scene of despair. In which year was that work unveiled to the world?

8. Consider that year carefully; how many different factors can evenly divide it?

9. Journey to the annals of comic book history; what year marks the establishment of the company that helped shape superhero comics in the past?

10. A notable figure in the industry earned an editorial position at DC Comics during a significant month, which falls within a year. Discover this moment in history.

11. Look beyond the pages of comic books; what elevation do you find listed beneath a description of faith in England?

12. In its numerical form, how many "1"s could you count in the binary representation of that elevation?

13. Delve into the corridors of a sci-fi anthology; in what year did a show exploring the cosmos first delight audiences on premium cable?

14. Convert 1963 kilometers into miles — what value do you arrive at, bridging distance and curiosity?

15. An entertainment institution dedicated to media was born in a pivotal year. What was the year of its founding?

16. Calculate the passage of days between the first of January, 1944, and the sixteenth of March, 2026 — how many days lie in that span?

17. Take the figure from clue sixteen and flip its digits. What number appears from this reversal?

18. A documentary capturing a personal journey had its premiere at a notable festival — what date was it released?

19. Seek out the rating bestowed by travelers on a thoroughfare named after a president. What score do they assign to Roosevelt Avenue?

20. The original music channel for trendsetters sprang to life in a crucial year — what was that year of its inception?

21. Now, calculate the result of the expression involving the star rating from clue four, the binary count from clue twelve, and the founding year from clue fifteen. What is the result of (4 + 6 + 1975) modulo 10? Remember, your answer shall be a single digit!

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Big_Painting_No._6` and extract `the artist of Big Painting No. 6`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Whaam!` and extract `the current location of Whaam! as given in the infobox`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Drowning_Girl` and extract `the year the painting Drowning Girl was created`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Charlton_Comics` and extract `the year listed in the infobox as the company's Founded date`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Dick_Giordano` and extract `the month and year Giordano was hired by DC Comics as an editor`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Music_of_the_Spheres_(The_Outer_Limits)` and extract `the year the series began broadcast on Showtime`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/PaleyFest` and extract `the year the Paley Center for Media was established`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Selena_Gomez:_My_Mind_%26_Me` and extract `the documentary's AFI Fest release date`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/4Music` and extract `the launch date of the original 4Music`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"Roy Lichtenstein"`.
- Clue 2: canonical extracted value `"Tate Modern, London"`.
- Clue 7: canonical extracted value `1963`.
- Clue 9: canonical extracted value `"1944"`.
- Clue 10: canonical extracted value `"April 1968"`.
- Clue 13: canonical extracted value `1995`.
- Clue 15: canonical extracted value `1975`.
- Clue 18: canonical extracted value `"2022-11-02"`.
- Clue 20: canonical extracted value `"15 August 2008"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 21: compute `(int_value(Clue 4) + int_value(Clue 12) + int_value(Clue 15)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_geocode` args `{"address": "Tate Modern, London"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 4: use the local map tool chain `maps_search_places` args `{"query": "Tate Modern, London"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 11: use the local map tool chain `maps_geocode` args `{"address": "Religion in England"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 19: use the local map tool chain `maps_search_places` args `{"query": "Roosevelt Avenue"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.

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
