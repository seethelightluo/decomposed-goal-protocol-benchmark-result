import fitz
import re
from collections import defaultdict

# Extract text from PDF
doc = fitz.open('/testbed/data/sales_report.pdf')
text = ''
for page in doc:
    text += page.get_text() + '\n'

pattern = re.compile(r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d+)\s+([\d,]+)\s+(North America|Europe|Asia|South America|Australia)\s+(Electronics|Clothing|Home Goods|Sports Equipment|Toys)')

rows = []
for m in pattern.finditer(text):
    month = m.group(1)
    units = int(m.group(2))
    revenue = int(m.group(3).replace(',', ''))
    region = m.group(4)
    product = m.group(5)
    rows.append((month, units, revenue, region, product))

region_units = defaultdict(int)
region_rev = defaultdict(int)
total_units = 0
total_rev = 0
xs = []
ys = []
for month, units, revenue, region, product in rows:
    region_units[region] += units
    region_rev[region] += revenue
    total_units += units
    total_rev += revenue
    xs.append(units)
    ys.append(revenue)

# Pearson correlation between units sold and revenue
n = len(xs)
mean_x = sum(xs)/n
mean_y = sum(ys)/n
num = sum((xi-mean_x)*(yi-mean_y) for xi, yi in zip(xs, ys))
den_x = (sum((xi-mean_x)**2 for xi in xs))**0.5
den_y = (sum((yi-mean_y)**2 for yi in ys))**0.5
corr = num/(den_x*den_y)

# linear regression y = a*x + b
sx = sum(xs)
sy = sum(ys)
sxx = sum(xi*xi for xi in xs)
sxy = sum(xi*yi for xi, yi in zip(xs, ys))
slope = (n*sxy - sx*sy)/(n*sxx - sx*sx)
intercept = (sy - slope*sx)/n

lines = []
lines.append('Sales Analysis: Relationship Between Revenue, Units Sold, and Regions')
lines.append('='*70)
lines.append('')
lines.append('1. OVERVIEW')
lines.append('-'*70)
lines.append(f'Total records analyzed: {n}')
lines.append(f'Total units sold: {total_units:,}')
lines.append(f'Total sales revenue: ${total_rev:,}')
lines.append(f'Overall average revenue per unit: ${total_rev/total_units:,.2f}')
lines.append('')
lines.append('2. RELATIONSHIP BETWEEN UNITS SOLD AND REVENUE')
lines.append('-'*70)
lines.append(f'Pearson correlation (units vs. revenue): {corr:.4f}')
lines.append('This indicates a strong positive linear relationship between the')
lines.append('number of units sold and the sales revenue generated.')
lines.append(f'Linear regression model: Revenue = {slope:.2f} * Units + {intercept:.2f}')
lines.append(f'(Each additional unit sold is associated with approx ${slope:.2f} in revenue.)')
lines.append('')
lines.append('3. REVENUE AND UNITS BY REGION')
lines.append('-'*70)
lines.append(f'{Region:<16}{Units
