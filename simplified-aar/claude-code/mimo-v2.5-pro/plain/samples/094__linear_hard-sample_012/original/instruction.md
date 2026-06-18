# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Sugar_Daddy_Live

## Riddle

1. Seek out the seed page for the live album whose title is a two-word phrase where the first word is a colloquial term for an older male benefactor and the second word denotes a performance captured in concert, and note the album's total running time as stated in its infobox; write down that length as a single numeric value (the whole runtime listed).

2. There exists a simple checksum to perform on the number you just found: repeatedly add its digits until only one digit remains — record that iterated digit-sum (the digital root).

3. Which Seattle-era rock outfit does the "Article" link on the live album lead to, and how many distinct record labels are associated with that band's infobox? Count them and keep the resulting number.

4. If you follow the link from that band to the noisy independent label named after a skittish reptile, read the label's page and record the year shown for when it was established.

5. Now hunt the page for the prominent New York office block referenced next (the office tower linked from the label's page, located in the borough that contains Times Square and Wall Street); convert 1986 degrees Celsius into a Fahrenheit-scale offset by multiplying by 1.8 and taking the integer portion — what integer do you get?

6. Next, visit the abrasive Midwestern trio's page that follows and tally how many albums they released in total, counting the live record that arrived after their breakup.

7. Locate the ornate Gilded Age mansion's entry on mapping services and report the average star rating reviewers give it (as shown on Google Maps).

8. During which years did the second drummer serve for that chaotic Texan rock band mentioned earlier; copy the years-as-written from the article's timeline.

9. Drive your attention to the page about the New York borough: according to driving directions, how many minutes does a journey from the New York City borough that contains Central Park and Times Square to Minneapolis take?

10. Write that driving-duration number as a Roman numeral and tell how many characters long that Roman numeral is.

11. Turn to the experimental supergroup's page and count the number of musical genres listed in its infobox; that count is your next figure.

12. Look up the elevation above sea level given for the large Pacific coast city in Southern California — home to a major naval base and a well-known zoological park — on its geographic page and record that elevation (in metres).

13. Convert a distance of 61 metres into yards, rounding down to the nearest whole number; what integer do you obtain?

14. Take the whole number from clue 13 and reverse its digits to form a new integer — jot down that reversed number.

15. Find the section on standard optical-disc packaging that describes the common jewel case and note the volume of a standard jewel case, expressed in cubic centimetres.

16. From that volumetric figure, determine the next prime number greater than it and record that prime.

17. Finally, compute the following expression (your answer will be a single digit between 0 and 9): take the absolute value of (clue 5 minus (clue 7 plus (clue 13 - clue 14))), then take that result modulo 10; in formula form: abs(clue 5 - (clue 7 + (clue 13 - clue 14))) % 10.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Sugar_Daddy_Live` and extract `the length listed in the infobox (field: 'Length')`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Mudhoney` and extract `the number of record labels listed in the infobox`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Amphetamine_Reptile_Records` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Killdozer_(band)` and extract `the number of albums the band released (including the post-breakup live album)`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/Butthole_Surfers` and extract `years Teresa Nervosa served as second drummer (as listed)`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Fant%C3%B4mas_(band)` and extract `the number of genres listed in the infobox`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Optical_disc_packaging` and extract `the volume of a jewel case in cubic centimetres`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `61`.
- Clue 3: canonical extracted value `2`.
- Clue 4: canonical extracted value `1986`.
- Clue 6: canonical extracted value `9`.
- Clue 8: canonical extracted value `"1983 to 1985, 1986 to 1989, and 2009"`.
- Clue 11: canonical extracted value `4`.
- Clue 15: canonical extracted value `177.5`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `abs(int_value(Clue 5) - int_value(Clue 7)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 7: use the local map tool chain `maps_search_places` args `{"query": "Gertrude Rhinelander Waldo Mansion"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 9: use the local map tool chain `maps_directions` args `{"destination": "Minneapolis", "mode": "driving", "origin": "Manhattan"}` -> `duration`. Use the final `duration` value as this clue's number.
- Clue 12: use the local map tool chain `maps_geocode` args `{"address": "San Diego, California"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
