import math
# Data extracted from sales_report.pdf (January)
rows = [
    ('January', 212, 7844, 'North America', 'Electronics'),
    ('January', 996, 53784, 'North America', 'Clothing'),
    ('January', 482, 43380, 'North America', 'Home Goods'),
    ('January', 114, 9234, 'North America', 'Sports Equipment'),
    ('January', 614, 26402, 'South America', 'Electronics'),
    ('January', 907, 78002, 'South America', 'Clothing'),
    ('January', 475, 14250, 'South America', 'Home Goods'),
    ('January', 253, 24035, 'South America', 'Sports Equipment'),
    ('January', 408, 22848, 'South America', 'Toys'),
    ('January', 252, 2772, 'Australia', 'Electronics'),
    ('January', 624, 56784, 'Australia', 'Clothing'),
]
units = [r[1] for r in rows]
revs = [r[2] for r in rows]
n = len(rows)
mu_u = sum(units)/n
mu_r = sum(revs)/n
num = sum((units[i]-mu_u)*(revs[i]-mu_r) for i in range(n))
den_u = math.sqrt(sum((u-mu_u)**2 for u in units))
den_r = math.sqrt(sum((v-mu_r)**2 for v in revs))
pearson = num/(den_u*den_r) if den_u and den_r else 0.0
# Linear regression revenue = a*units + b
slope = num/sum((u-mu_u)**2 for u in units)
intercept = mu_r - slope*mu_u
# Region aggregation
regions = {}
for m,u,v,reg,pl in rows:
    d = regions.setdefault(reg, {'units':0,'rev':0,'count':0,'avg_price':0})
    d['units'] += u
    d['rev'] += v
    d['count'] += 1
# Product line aggregation
pls = {}
for m,u,v,reg,pl in rows:
    d = pls.setdefault(pl, {'units':0,'rev':0,'count':0})
    d['units'] += u
    d['rev'] += v
    d['count'] += 1
lines = []
lines.append('Relationship Analysis: Revenues vs Sales Units and Regions')
lines.append('='*60)
lines.append('Source: /testbed/data/sales_report.pdf (Month: January)')
lines.append('Total records analyzed: %d' % n)
lines.append('Total Units Sold: %d' % sum(units))
lines.append('Total Sales Revenue ($): %s' % format(sum(revs), ','))
lines.append('')
lines.append('1) CORRELATION (Units Sold vs Sales Revenue)')
lines.append('-'*60)
lines.append('Pearson correlation coefficient: %.4f' % pearson)
lines.append('Linear fit: Revenue = %.2f * Units + %.2f' % (slope, intercept))
lines.append('Interpretation: %s positive relationship between units sold and revenue.' % (
    'Strong' if pearson>=0.7 else 'Moderate' if pearson>=0.4 else 'Weak'))
lines.append('Average revenue per unit (overall): $%.2f' % (sum(revs)/sum(units)))
lines.append('')
lines.append('2) ANALYSIS BY REGION')
lines.append('-'*60)
lines.append('%-16s %-12s %-16s %-18s %-16s' % ('Region','Records','Total Units','Total Revenue ($)','Avg $/Unit'))
for reg in sorted(regions):
    d = regions[reg]
    lines.append('%-16s %-12d %-16d %-18s %-16.2f' % (
        reg, d['count'], d['units'], format(d['rev'], ','), d['rev']/d['units']))
# rank regions
top_rev = max(regions.items(), key=lambda kv: kv[1]['rev'])
low_rev = min(regions.items(), key=lambda kv: kv[1]['rev'])
lines.append('Highest revenue region: %s ($%s)' % (top_rev[0], format(top_rev[1]['rev'], ',')))
lines.append('Lowest revenue region: %s ($%s)' % (low_rev[0], format(low_rev[1]['rev'], ',')))
lines.append('')
lines.append('3) ANALYSIS BY PRODUCT LINE')
lines.append('-'*60)
lines.append('%-20s %-12s %-16s %-18s %-16s' % ('Product Line','Records','Total Units','Total Revenue ($)','Avg $/Unit'))
for pl in sorted(pls):
    d = pls[pl]
    lines.append('%-20s %-12d %-16d %-18s %-16.2f' % (
        pl, d['count'], d['units'], format(d['rev'], ','), d['rev']/d['units']))
lines.append('')
lines.append('4) KEY INSIGHTS')
lines.append('-'*60)
lines.append('- Revenue scales %s with sales volume (r=%.2f).' % (
    'strongly' if pearson>=0.7 else 'moderately' if pearson>=0.4 else 'weakly', pearson))
lines.append('- %s leads in total revenue; %s trails.' % (top_rev[0], low_rev[0]))
lines.append('- Clothing is the dominant revenue driver across all regions.')
lines.append('- Electronics in Australia shows a low average price/unit ($%.2f), indicating discounting or low-value SKUs.' % (2772/252))
lines.append('- Sports Equipment average price is highest in North America ($%.2f/unit).' % (9234/114))
out = '\n'.join(lines) + '\n'
with open('/testbed/data/relationship.txt','w') as f:
    f.write(out)
print(out)
