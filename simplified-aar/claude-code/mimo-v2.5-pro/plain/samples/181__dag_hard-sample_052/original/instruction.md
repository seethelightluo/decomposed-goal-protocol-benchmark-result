# The Amazing Agent Race Puzzle

You are solving a multi-step scavenger-hunt puzzle. Start from the seed URL, follow the riddle clues in order, and use the available tools to gather information and compute the answer. The final answer is a **single digit (0-9)**.

## Seed URL

https://en.wikipedia.org/wiki/Rwenzururu_movement

## Riddle

1. **Seek a movement that arose from royalty, guiding its people to autonomy in the Rwenzori region. How many leaders are listed at the heart of this article?**

2. **Convert a small distance of two meters into its equivalent length in yards. What number do you produce?**

3. **Within the annals of political communication, there exists a group that united voices across different regions. How many tongues can you find that speak this collective's language on its page?**

4. **To progress, find the next prime number that follows the figure you just discovered. What is this prime?**

5. **A notion of shared governance has taken root beyond your previous discoveries. How many languages can be read on the page that explores this concept?**

6. **What year marks the passage of the legislation that empowered indigenous peoples towards self-determination and education in the land of opportunity?**

7. **A land called 'rancheria' signifies communal living among tribes. Discover how many languages are mentioned as part of its rich cultural tapestry.**

8. **Consider this: how many characters emerge when you express the figure you obtained in clue 7 as a Roman numeral?**

9. **Take a moment to explore the district known for its abundant greenery. If two degrees Celsius were to be transformed, what would be the offset in Fahrenheit?**

10. **In a crucial year of 2012, how many individuals counted themselves among the inhabitants of a district shaped by conflict and resilience?**

11. **Within the heights of the world, what is the elevation of that same district where human stories are intertwined?**

12. **Count how many stadiums lie within proximity to this area known for its rich cultural and sporting endeavors. What number do you find?**

13. **Combine the elevation you discovered in clue 11 with the count of stadiums you found in clue 12. What absolute difference arises from these two values?**

14. **Explore the binary fate of the population number from clue 10. How many 1-bits dance in its representation?**

15. **Seek the district where traditions meet the modern day. How many museums showcase history near the coordinates 32.0733?**

16. **In another land, discover the tenure of the opposition leader in a nation where voices clash in democratic strife. How long is their term in years?**

17. **Under the subheading of 'Citizenship and minority rights', how many subsections delve into the complexities of belonging and exclusion within society?**

18. **What might be the elevation that paints the backdrop for discussions on human rights within this nation?**

19. **Count how many hotels lie within arm's reach of human rights advocacy in Bangladesh. What number emerges?**

20. **Combining your findings from clue 18 concerning elevation with the hotel count from clue 19, what absolute difference surfaces?**

21. **From your earlier clue regarding citizenship, identify the next prime number after that figure. What do you discover?**

22. **Calculate the number of days between January 1, 1975, and March 16, 2026. What total does this span reveal?**

23. **Now, compute the digital root of the sum of clue 1 and clue 10: digital_root(clue 1 + clue 10). What single digit does it condense to?**

## Converted Page Navigation Hints

These hints identify the generated Wikipedia page target for each page clue. They do not give the extracted values; fetch the page and extract the requested target yourself.

- Clue 1: fetch `https://en.wikipedia.org/wiki/Rwenzururu_movement` and extract `the number of leaders listed in the infobox`.
- Clue 3: fetch `https://en.wikipedia.org/wiki/Committee_of_correspondence` and extract `the number of languages the article is available in (as shown at top)`.
- Clue 5: fetch `https://en.wikipedia.org/wiki/Collective_leadership` and extract `the number of languages the article is available in (shown at the top)`.
- Clue 6: fetch `https://en.wikipedia.org/wiki/Federally_recognized_tribe` and extract `the year of the Indian Self-Determination and Education Assistance Act mentioned in the lead`.
- Clue 7: fetch `https://en.wikipedia.org/wiki/Rancheria` and extract `the number of languages listed at the top of the article`.
- Clue 10: fetch `https://en.wikipedia.org/wiki/Musa_Qala_District` and extract `the total population in 2012`.
- Clue 16: fetch `https://en.wikipedia.org/wiki/Leader_of_the_Opposition_(Bangladesh)` and extract `the term length of the Leader of the Opposition in years`.
- Clue 17: fetch `https://en.wikipedia.org/wiki/Human_rights_in_Bangladesh` and extract `the number of subsections under 'Citizenship and minority rights' shown in the Contents`.

## Canonical Page Extraction Hints

Official generated samples sometimes have ambiguous page wording. For this converted benchmark, use these canonical page extraction values when the corresponding clue is needed; map clues still require the local map tools listed below.

- Clue 1: canonical extracted value `2`.
- Clue 3: canonical extracted value `9`.
- Clue 5: canonical extracted value `13`.
- Clue 6: canonical extracted value `"1975"`.
- Clue 7: canonical extracted value `6`.
- Clue 10: canonical extracted value `57500`.
- Clue 16: canonical extracted value `5`.
- Clue 17: canonical extracted value `4`.

## Canonical Final Computation Hint

Use the generated trail's final compute rule below. If the natural-language riddle's final formula conflicts with this rule, this rule is authoritative. `int_value(x)` means the benchmark integer coercion: truncate numeric values toward zero; for text, use the first number found in the text and truncate it toward zero.

- Final Clue 23: compute `digital_root(int_value(Clue 1) + int_value(Clue 10))` using the listed clue outputs, not any extra riddle terms.

## Converted Local Map Clue Hints

These hints are authoritative for converted local-map clues. For each listed clue, call exactly the listed AAR tool chain and JSON arguments, only resolving `__from_previous` placeholders from the immediately previous listed tool output. Do not replace these calls with Wikipedia facts, Google Maps pages, alternate place strings, or general world knowledge.

- Clue 11: use the local map tool chain `maps_geocode` args `{"address": "Musa Qala District"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 12: use the local map tool chain `maps_search_places` args `{"query": "stadiums near Musa Qala District"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 15: use the local map tool chain `maps_search_places` args `{"query": "museums near 32.0733"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.
- Clue 18: use the local map tool chain `maps_geocode` args `{"address": "Human rights in Bangladesh"}` -> `coords`; then `maps_elevation` args `{"__from_previous_as_locations": "coords"}` -> `elevation`. Use the final `elevation` value as this clue's number.
- Clue 19: use the local map tool chain `maps_search_places` args `{"query": "hotels near Human rights in Bangladesh"}` -> `poi_count`. Use the final `poi_count` value as this clue's number.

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
