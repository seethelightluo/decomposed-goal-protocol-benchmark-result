# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Carsten_Smith

## Riddle

Here is the revised riddle:

1. Seek the biographical page about the former Chief Justice who led Norway’s Supreme Court during the late 20th century; from its opening summary, record the years during which he served in that role.

2. What monastic office, ranked below an abbot and commonly styled with a single word, has a Wikipedia entry whose maintenance banner shows a month and year requesting more citations — note that month and year.

3. There exists a page about the diocesan leader for the county town at the edge of the Lake District; read its introductory material and take down the year given as the foundation/establishment of that see.

4. The figure you uncovered in clue 3: determine how many positive divisors that year has, and give that count as your next number.

5. If you consult the article on Somerset’s ceremonial county officer charged with nomination and appointment duties, capture the year of the statute now controlling eligibility for those nominations and appointments.

6. In the historical overview of the Commons before reform, identify the year in which the two kingdoms were joined to form Great Britain; report that year.

7. The chamber’s muster roll for the sixth post-union Parliament lists how many Members of Parliament returned in 1722? Locate that article and note the number of MPs.

8. One computation hides in a calendar: how many days elapse between 2012-01-01 and 2026-03-16? Provide the total day count.

9. Locate the page detailing the statute that tidied many older enactments and state the date on which it received royal assent.

10. Multiply 1133 by 1.8 and take the integer part of the product; what integer does that arithmetic produce?

11. Take the number from clue 10 and iteratively sum its digits until a single digit remains — what is that digital root?

12. Browse the article that explains the formal revocation of laws and count how many language editions are linked near the top of the page; record that count.

13. Now take the count from clue 12 and report its largest prime factor.

14. Convert 1133 metres into feet (use 3.28084 feet per metre and report the integer part of the result); what integer do you obtain?

15. Visit the article that explains the practice of granting jobs, contracts, or other favors to political supporters in exchange for support, and note how many language editions are listed in its interlanguage links.

16. Compute the largest prime factor of the number you found in clue 15 and write that prime down.

17. On a map search centered at latitude 37.2914, count how many stadiums appear nearby; what is that count?

18. Search the article about municipal or municipal-style mergers and give the month and year shown in its “needs additional citations” banner.

19. In the section listing early national seats, how many distinct cities served as the seat of government of the new United States during and immediately after the Revolution?

20. Using a places/rating lookup for the famous Paris venue associated with the grand race, what numeric Google Maps rating is shown for that place?

21. In the article cataloguing Australia's state and territory legislatures, count the subsections listed under the table-of-contents heading for “States and territories.”

22. Convert the number from clue 21 into binary and count how many 1-bits appear; that count is your value here.

23. Compute the absolute difference between clue 12 and clue 13, then take that result modulo 10 (explicitly: compute abs(clue12 - clue13) % 10). The final answer should be a single digit (0–9).

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Carsten_Smith` and extract `years he served as Chief Justice of the Supreme Court of Norway`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/Prior_(ecclesiastical)` and extract `the month and year shown in the maintenance template requesting additional citations`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Bishop_of_Carlisle` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/High_Sheriff_of_Somerset` and extract `the year of the act controlling eligibility for nomination and appointment of high sheriffs`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Unreformed_House_of_Commons` and extract `year of the Act of Union which united the Kingdoms of Scotland and England to form Great Britain`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/6th_Parliament_of_Great_Britain` and extract `the number of MPs elected to the 6th Parliament of Great Britain in 1722`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Statute_Law_Revision_Act_1887` and extract `the date of royal assent`.
- Clue 12: fetch `https://en.wikipedia.org/wiki/Repeal` and extract `the number of language links shown near the top of the article`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Patronage` and extract `number of languages listed in the interlanguage links`.
- Clue 18: fetch `https://en.wikipedia.org/wiki/Amalgamation_(politics)` and extract `the month and year shown in the 'needs additional citations' maintenance template`.
- Clue 19: fetch `https://en.wikipedia.org/wiki/Federal_capital` and extract `the number of cities that served as the capital of the new United States during and immediately after the American Revolution`.
- Clue 21: fetch `https://en.wikipedia.org/wiki/Parliaments_of_the_Australian_states_and_territories` and extract `the number of subsections listed under 'States and territories' in the table of contents`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `"1991–2002"`.
- Clue 2: canonical extracted value `"June 2012"`.
- Clue 3: canonical extracted value `1133`.
- Clue 5: canonical extracted value `"1887"`.
- Clue 6: canonical extracted value `"1707"`.
- Clue 7: canonical extracted value `558`.
- Clue 9: canonical extracted value `"16 September 1887"`.
- Clue 12: canonical extracted value `15`.
- Clue 15: canonical extracted value `15`.
- Clue 18: canonical extracted value `"January 2013"`.
- Clue 19: canonical extracted value `8`.
- Clue 21: canonical extracted value `11`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 23: compute `abs(int_value(Clue 12) - int_value(Clue 13)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 17: use the local map tool chain `maps_search_places` args `{"query": "stadiums near 37.2914"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 20: use the local map tool chain `maps_search_places` args `{"query": "Prix de l'Arc de Triomphe"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.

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
