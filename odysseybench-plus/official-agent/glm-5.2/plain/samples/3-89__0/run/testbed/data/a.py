import fitz, re, os
from collections import defaultdict

doc = fitz.open('/testbed/data/sales_report.pdf')
text = ''.join(p.get_text() for p in doc)
months = 'January|February|March|April|May|June|July|August|September|October|November|December'
regs = 'North America|Europe|Asia|South America|Australia'
prods = 'Electronics|Clothing|Home Goods|Sports Equipment|Toys'
pat = re.compile('(' + months + r')\s+(\d+)\s+([\d,]+)\s+(' + regs + ')\s+(' + prods + ')')
rows = []
for m in pat.finditer(text):
    rows.append((m.group(1), int(m.group(2)), int(m.group(3).replace(',','')), m.group(4), m.group(5)))
ru, rr, pu, pr = defaultdict(int), defaultdict(int), defaultdict(int), defaultdict(int)
tu = tr = 0
xs, ys = [], []
for month, u, r, reg, prod in rows:
    ru[reg] += u; rr[reg] += r; pu[prod] += u; pr[prod] += r
    tu += u; tr += r; xs.append(u); ys.append(r)
n = len(xs)
mx, my = sum(xs)/n, sum(ys)/n
num = sum((xs[i]-mx)*(ys[i]-my) for i in range(n))
den = (sum((x-mx)**2 for x in xs) * sum((y-my)**2 for y in ys))**0.5
corr = num/den
sx, sy = sum(xs), sum(ys)
sxx = sum(x*x for x in xs); sxy = sum(xs[i]*ys[i] for i in range(n))
slope = (n*sxy-sx*sy)/(n*sxx-sx*sx); inter = (sy-slope*sx)/n
os.makedirs('/testbed/data/report', exist_ok=True)
L = []
L.append('Sales Analysis: Relationship Between Revenue, Units Sold, and Regions')
L.append('='*70)
L.append('')
L.append('1. OVERVIEW')
L.append('   Total records analyzed: ' + str(n))
L.append('   Total units sold: ' + format(tu, ','))
L.append('   Total sales revenue: $' + format(tr, ','))
L.append('   Overall average revenue per unit: $' + format(round(tr/tu, 2), ','))
L.append('')
L.append('2. RELATIONSHIP BETWEEN UNITS SOLD AND REVENUE')
L.append('   Pearson correlation (units vs revenue): ' + str(round(corr, 4)))
L.append('   Linear regression: Revenue = ' + str(round(slope, 2)) + ' * Units + ' + str(round(inter, 2)))
L.append('   Each additional unit sold is associated with approx $' + str(round(slope, 2)) + ' in revenue.')
L.append('   The high correlation indicates a strong positive linear relationship between sales volume and revenue.')
L.append('')
L.append('3. REVENUE AND UNITS BY REGION')
L.append('   (sorted by revenue, descending)')
order = sorted(rr.keys(), key=lambda r: rr[r], reverse=True)
for r in order:
    L.append('   ' + r + ': ' + format(ru[r], ',') + ' units, $' + format(rr[r], ',') + ' revenue, avg $' + format(round(rr[r]/ru[r], 2), ',') + '/unit (' + str(round(100*rr[r]/tr, 2)) + '% of total revenue)')
L.append('')
L.append('4. REGIONAL INSIGHTS')
L.append('   Highest revenue region: ' + order[0] + ' ($' + format(rr[order[0]], ',') + ')')
L.append('   Lowest revenue region: ' + order[-1] + ' ($' + format(rr[order[-1]], ',') + ')')
L.append('   Revenue spread (top - bottom): $' + format(rr[order[0]]-rr[order[-1]], ','))
L.append('')
L.append('5. CONCLUSION')
L.append('   Revenue is strongly driven by sales volume (units sold), with a correlation near 1.0.')
L.append('   Among regions, ' + order[0] + ' leads total revenue while ' + order[-1] + ' contributes the least.')
open('/testbed/data/report/analysis.txt', 'w').write('\n'.join(L) + '\n')
print('Rows:', n, 'Corr:', round(corr, 4), 'Total rev:', tr)
