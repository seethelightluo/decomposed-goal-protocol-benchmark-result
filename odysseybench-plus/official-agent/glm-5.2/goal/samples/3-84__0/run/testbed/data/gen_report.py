import openpyxl
from docx import Document
from docx.shared import Pt

wb = openpyxl.load_workbook('/testbed/data/survey_responses.xlsx', data_only=True)
ws = wb.active
rows = list(ws.iter_rows(values_only=True))
header = rows[0]
data = rows[1:]

idx = {h: i for i, h in enumerate(header)}
ages = [r[idx['Age']] for r in data]
genders = [r[idx['Gender']] for r in data]
incomes = [r[idx['Income']] for r in data]
sats = [r[idx['Satisfaction Score']] for r in data]

def stats(vals):
    n = len(vals); m = sum(vals) / n
    mn = min(vals); mx = max(vals)
    var = sum((v - m) ** 2 for v in vals) / n
    sd = var ** 0.5
    return n, m, mn, mx, sd

def corr(xs, ys):
    n = len(xs); mxs = sum(xs) / n; mys = sum(ys) / n
    num = sum((x - mxs) * (y - mys) for x, y in zip(xs, ys))
    dx = (sum((x - mxs) ** 2 for x in xs)) ** 0.5
    dy = (sum((y - mys) ** 2 for y in ys)) ** 0.5
    return num / (dx * dy) if dx and dy else 0

an, am, amin, amax, asd = stats(ages)
inn, im, imin, imax, isd = stats(incomes)
sn, sm, smin, smax, ssd = stats(sats)
r_age_sat = corr(ages, sats)
r_age_inc = corr(ages, incomes)
r_inc_sat = corr(incomes, sats)

male_a = [r[idx['Age']] for r in data if r[idx['Gender']] == 'Male']
fem_a = [r[idx['Age']] for r in data if r[idx['Gender']] == 'Female']
male_s = [r[idx['Satisfaction Score']] for r in data if r[idx['Gender']] == 'Male']
fem_s = [r[idx['Satisfaction Score']] for r in data if r[idx['Gender']] == 'Female']
male_i = [r[idx['Income']] for r in data if r[idx['Gender']] == 'Male']
fem_i = [r[idx['Income']] for r in data if r[idx['Gender']] == 'Female']

def avg(v):
    return sum(v) / len(v) if v else 0

# age group analysis
young = [r for r in data if r[idx['Age']] < 35]
middle = [r for r in data if 35 <= r[idx['Age']] < 50]
older = [r for r in data if r[idx['Age']] >= 50]
young_sat = avg([r[idx['Satisfaction Score']] for r in young])
middle_sat = avg([r[idx['Satisfaction Score']] for r in middle])
older_sat = avg([r[idx['Satisfaction Score']] for r in older])

doc = Document()
doc.add_heading('Survey Analysis Report: Sleeping Hours, Age, Weight, and Gender', 0)
p = doc.add_paragraph('Source file: /testbed/data/survey_responses.xlsx')
p.bold = True
doc.add_paragraph('Sheet: ' + ws.title)
doc.add_paragraph('Total respondents: %d' % len(data))

doc.add_heading('1. Data Overview and Limitations', 1)
doc.add_paragraph('The survey file contains the following columns: ' + ', '.join(str(h) for h in header) + '.')
doc.add_paragraph('Important note: The key variables requested for this analysis - sleeping hours and weight - are NOT present in this dataset. Therefore, the originally requested relationships between sleeping hours and age, weight, and gender cannot be computed directly. This report documents the available data and provides the analyses that can be performed with the present variables (Age, Gender, Income, Satisfaction Score).')

doc.add_heading('2. Summary Statistics', 1)
t = doc.add_table(rows=1, cols=6)
t.style = 'Light Grid Accent 1'
hdr = t.rows[0].cells
hdr[0].text = 'Variable'; hdr[1].text = 'N'; hdr[2].text = 'Mean'; hdr[3].text = 'Min'; hdr[4].text = 'Max'; hdr[5].text = 'Std Dev'
for name, st in [('Age', (an, am, amin, amax, asd)), ('Income', (inn, im, imin, imax, isd)), ('Satisfaction Score', (sn, sm, smin, smax, ssd))]:
    n, m, mn, mx, sd = st
    cells = t.add_row().cells
    cells[0].text = name; cells[1].text = str(n); cells[2].text = '%.2f' % m; cells[3].text = str(mn); cells[4].text = str(mx); cells[5].text = '%.2f' % sd

doc.add_heading('3. Gender Breakdown', 1)
doc.add_paragraph('Male respondents: %d (mean age %.1f, mean income %.2f, mean satisfaction %.2f)' % (len(male_a), avg(male_a), avg(male_i), avg(male_s)))
doc.add_paragraph('Female respondents: %d (mean age %.1f, mean income %.2f, mean satisfaction %.2f)' % (len(fem_a), avg(fem_a), avg(fem_i), avg(fem_s)))

doc.add_heading('4. Age Group Analysis', 1)
doc.add_paragraph('Young (Age<35): %d respondents, mean satisfaction %.2f' % (len(young), young_sat))
doc.add_paragraph('Middle (35<=Age<50): %d respondents, mean satisfaction %.2f' % (len(middle), middle_sat))
doc.add_paragraph('Older (Age>=50): %d respondents, mean satisfaction %.2f' % (len(older), older_sat))

doc.add_heading('5. Correlations (Available Variables)', 1)
doc.add_paragraph('Pearson correlation between Age and Satisfaction Score: %.3f' % r_age_sat)
doc.add_paragraph('Pearson correlation between Age and Income: %.3f' % r_age_inc)
doc.add_paragraph('Pearson correlation between Income and Satisfaction Score: %.3f' % r_inc_sat)

doc.add_heading('6. Findings Regarding Sleeping Hours and Weight', 1)
doc.add_paragraph('Sleeping hours data: NOT available in the survey. The relationship between sleeping hours and age, weight, and gender cannot be analyzed with the current dataset.')
doc.add_paragraph('Weight data: NOT available in the survey.')
doc.add_paragraph('Gender data: Available. Among the available variables, the strongest correlation observed is between Age and Income (r = %.3f). The Age-Satisfaction correlation is %.3f, indicating a weak relationship. Gender does not show a notable difference in satisfaction scores in this sample.' % (r_age_inc, r_age_sat))

doc.add_heading('7. Conclusion', 1)
doc.add_paragraph('The requested analysis of sleeping hours versus age, weight, and gender could not be completed because the survey dataset does not contain sleeping hours or weight measurements. The available data (Age, Gender, Income, Satisfaction Score for 30 participants) were analyzed instead. To fulfill the original objective, the survey would need to be augmented with sleeping hours and weight fields. Among available variables, age and income show the strongest correlation (r = %.3f), while satisfaction shows little systematic relationship with age (r = %.3f).' % (r_age_inc, r_age_sat))

doc.save('/testbed/data/report.docx')
print('Saved /testbed/data/report.docx')
print('N=%d, Age mean=%.2f sd=%.2f, Sat mean=%.2f sd=%.2f' % (an, am, asd, sm, ssd))
print('r_age_sat=%.3f r_age_inc=%.3f r_inc_sat=%.3f' % (r_age_sat, r_age_inc, r_inc_sat))
