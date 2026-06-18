# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Katia_Elizarova

## Riddle

Here is the revised riddle:

1. Seek the Wikipedia page for a Russian model and actress known for her appearances in international fashion shows, and record the subject's date of birth as given on that page.

2. There exists an entry for a Manhattan neighborhood famed for art galleries and the High Line; using latitude 40.74639, count how many hotels are located nearby.

3. How many positive divisors does the hotel-count you just found possess?

4. If you open the article about cinema in the United States, inspect the table of contents entry that treats the film world’s intersection with politics and report how many subsections appear beneath that topic.

5. The studio reached by following the link from that film-industry page—a company whose name pairs a number-of-years with a sly animal—lists an establishment year in its summary; what is that year?

6. Once you have that founding year, add together its distinct prime factors and note the sum.

7. A veteran comic-filmmaker born in 1926 might ask you to calculate a span: how many days elapse between 1986‑08‑17 and 2026‑03‑20?

8. (On the page for the studio whose emblem is a roaring lion, examine the History section and count how many subsections it contains.)

9. Next, express the subsection count from clue 8 as a Roman numeral and report how many characters that numeral contains.

10. Identify the theatre located at 2124 Broadway at 74th Street; what star rating does it have on Google Maps?

11. Which animation studio produced the Minions and Despicable Me, and on its page what date is given for the company's founding?

12. Find the article about people of Italian descent living outside Italy and give the total population figure listed in its overview.

13. Tell how many language links appear beneath the title of the page describing Americans of Italian ancestry.

14. Determine the elevations (in metres) of Turin, Florence, Rome and Brindisi, then add those four elevation values together to produce a single number.

15. Now take that summed elevation from clue 14 and reverse its digits to form a new number.

16. Recall the pizza chain that once traded under the name DomiNick's Pizza; what years did it use that name?

17. Compute the final single-digit answer by performing this arithmetic: abs(clue 7 - clue 9) % 10. The result of that expression is your one-digit answer (0–9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Katia_Elizarova` and extract `the subject's date of birth`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/American_film_industry` and extract `the number of subsections listed under Hollywood and politics in the Contents`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/20th_Century_Fox` and extract `the founding/establishment year in the infobox (field: 'Founded')`.
- Clue 8: fetch `https://en.wikipedia.org/wiki/MGM` and extract `the number of subsections under History`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/Illumination_(company)` and extract `the founding date of the company`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Italian_diaspora` and extract `the total population of the Italian diaspora as given in the infobox`.
- Clue 13: fetch `https://en.wikipedia.org/wiki/Italian_Americans` and extract `the number of languages shown under the article title`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Domino%27s` and extract `the years the company used the name DomiNick's Pizza`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"17 August 1986"`.
- Clue 4: canonical extracted value `2`.
- Clue 5: canonical extracted value `31`.
- Clue 8: canonical extracted value `12`.
- Clue 11: canonical extracted value `"January 17, 2007"`.
- Clue 12: canonical extracted value `80000000`.
- Clue 13: canonical extracted value `33`.
- Clue 16: canonical extracted value `"1960–1965"`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 17: compute `abs(int_value(Clue 7) - int_value(Clue 9)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 2: use the local map tool chain `maps_search_places` args `{"query": "hotels near 40.74639"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 10: use the local map tool chain `maps_search_places` args `{"query": "2124 Broadway \"Broadway (Manhattan)\") (at 74th Street \"74th Street (Manhattan)\"))"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.
- Clue 14: use the local map tool chain `maps_geocode` args `{"address": "Turin (1861–1865) * Florence (1865–1871) * Rome (1871–1946) * Brindisi (1943–1944; *de facto*)"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.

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
