# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Chainlink_(blockchain)

## Riddle

1. Seek the entry that describes how a decentralized oracle empowers smart contracts — uncover its maximum token supply.

2. What overarching concept, synonymous with automation and intellect, is encapsulated in just a few letters at the top of a related page?

3. From your last discovery, how many repositories of literary knowledge are within visiting distance?

4. The investigation continues through the domain of algorithms — find the page that discusses a framework that predicts outcomes. What is its linguistic reach?

5. In which vibrant academic institution, known for its pivotal role in research, did the seeds of innovation sprout? Look for the year it planted its roots.

6. To understand its earlier beginnings, sum the digits of that establishment year.

7. Navigate next to a page detailing a storied sports franchise known for its pinstriped uniforms. How many translations of this iconic team’s story are available globally?

8. Flip the digits of that number from clue 7 to unveil a fresh perspective — what new value emerges?

9. Next, direct your focus to a domain where risk is calculated regularly. How many languages exist at the top of this page about financial protection?

10. How busy is the land of the Alligator? Count the eateries nearby this expansive wetland.

11. Identify the primary institution that lends support for global economic stability. When did it first embark on its mission?

12. Transform the founding year of this monetary institution into Roman numerals and reveal the total number of symbols it employs.

13. Seek out the land where the queen reigns supreme with her 88 kilometers of rich history — what is this distance expressed in miles?

14. Now, consider the digits of the number you just uncovered; what is their sum?

15. Find out when the pinnacle of legal judgments in a nation was born. What year did it come into existence?

16. With a look at the highest point of this legal monument, how far does it tower above sea level?

17. How many centers of culture stand close to this institution of justice?

18. Combine the towering elevation of this court and the count of cultural centers. What do you get when you sum these two figures?

19. Seek the opinion of the masses; what star rating do visitors give to this judicial landmark?

20. Journey over to an esteemed university that nurtures minds beyond borders — when did it first open its doors?

21. What linguistic diversity can you find on the page of economic shifts and price changes?

22. Finally, calculate the absolute difference between the number of libraries near AI from clue 3 and the miles from clue 13, and then find its remainder when divided by 10. This result will be your single digit answer.

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Chainlink_(blockchain)` and extract `the supply limit of Chainlink's token`.
- Clue 2: fetch `https://en.wikipedia.org/wiki/AI` and extract `the number of languages listed at the top of the article`.
- Clue 4: fetch `https://en.wikipedia.org/wiki/Machine_learning_model` and extract `the number of languages the article is available in`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/University_of_California,_Berkeley` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/New_York_Yankees` and extract `the number of language editions indicated at the top of the article ("languages")`.
- Clue 9: fetch `https://en.wikipedia.org/wiki/Insurance_industry` and extract `the number of languages listed at the top of the article`.
- Clue 11: fetch `https://en.wikipedia.org/wiki/World_Bank` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 15: fetch `https://en.wikipedia.org/wiki/Supreme_Court_of_the_United_States` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 20: fetch `https://en.wikipedia.org/wiki/University_of_Edinburgh` and extract `the founding/establishment year in the infobox (field: 'Established')`.
- Clue 21: fetch `https://en.wikipedia.org/wiki/Inflation` and extract `the number of languages the article is available in (as shown at the top of the page)`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `1000000000`.
- Clue 2: canonical extracted value `174`.
- Clue 4: canonical extracted value `88`.
- Clue 5: canonical extracted value `23`.
- Clue 7: canonical extracted value `58`.
- Clue 9: canonical extracted value `94`.
- Clue 11: canonical extracted value `4`.
- Clue 15: canonical extracted value `4`.
- Clue 20: canonical extracted value `1583`.
- Clue 21: canonical extracted value `121`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 22: compute `abs(int_value(Clue 3) - int_value(Clue 4)) % 10` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 3: use the local map tool chain `maps_search_places` args `{"query": "libraries near AI"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 10: use the local map tool chain `maps_search_places` args `{"query": "restaurants near Miami-Dade"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 16: use the local map tool chain `maps_geocode` args `{"address": "Supreme Court of the United States"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 17: use the local map tool chain `maps_search_places` args `{"query": "museums near Supreme Court of the United States"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 19: use the local map tool chain `maps_search_places` args `{"query": "Supreme Court of the United States"}` -> `place_rating`. Use the final `place_rating` value as this clue's number.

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
