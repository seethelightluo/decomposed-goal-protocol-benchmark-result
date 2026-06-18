import openpyxl
wb = openpyxl.load_workbook(survey_responses.xlsx)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
print(TOTAL_ROWS, len(rows))
data = [(r[1], r[4]) for r in rows[1:] if r[4] is not None]
best = max(data, key=lambda x: x[1])
print(AGE_WITH_HIGHEST_SCORE, best[0], SCORE, best[1])
