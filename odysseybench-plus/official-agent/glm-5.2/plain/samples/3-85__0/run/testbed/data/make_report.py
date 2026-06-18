import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import openpyxl
import numpy as np

wb = openpyxl.load_workbook('/testbed/data/survey_responses.xlsx', data_only=True)
ws = wb.active

rows = list(ws.iter_rows(min_row=2, values_only=True))
ages = np.array([r[1] for r in rows], dtype=float)
genders = [r[2] for r in rows]
incomes = np.array([r[3] for r in rows], dtype=float)
satisfaction = np.array([r[4] for r in rows], dtype=float)

colors = ['blue' if g == 'Male' else 'red' for g in genders]
male_sat = [s for g, s in zip(genders, satisfaction) if g == 'Male']
female_sat = [s for g, s in zip(genders, satisfaction) if g == 'Female']
male_age = [a for g, a in zip(genders, ages) if g == 'Male']
female_age = [a for g, a in zip(genders, ages) if g == 'Female']

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle('Survey Analysis Report\nNote: Sleeping Hours and Weight columns are NOT present in the dataset.\nShowing relationships among available variables: Age, Gender, Income, Satisfaction.', fontsize=11, fontweight='bold')

ax1 = axes[0, 0]
ax1.scatter(ages, satisfaction, c=colors, alpha=0.7, s=60)
ax1.set_xlabel('Age')
ax1.set_ylabel('Satisfaction Score')
ax1.set_title('Age vs Satisfaction Score (Blue=Male, Red=Female)')
ax1.grid(True, alpha=0.3)

ax2 = axes[0, 1]
ax2.boxplot([male_sat, female_sat], labels=['Male', 'Female'])
ax2.set_ylabel('Satisfaction Score')
ax2.set_title('Satisfaction Distribution by Gender')
ax2.grid(True, alpha=0.3)

ax3 = axes[1, 0]
ax3.scatter(ages, incomes, c=colors, alpha=0.7, s=60)
ax3.set_xlabel('Age')
ax3.set_ylabel('Income')
ax3.set_title('Age vs Income (Blue=Male, Red=Female)')
ax3.grid(True, alpha=0.3)

ax4 = axes[1, 1]
avg_male_sat = np.mean(male_sat)
avg_female_sat = np.mean(female_sat)
bars = ax4.bar(['Male', 'Female'], [avg_male_sat, avg_female_sat], color=['blue', 'red'], alpha=0.7)
ax4.set_ylabel('Average Satisfaction Score')
ax4.set_title('Average Satisfaction by Gender')
for bar, v in zip(bars, [avg_male_sat, avg_female_sat]):
    ax4.text(bar.get_x() + bar.get_width()/2, v + 0.1, format(v, '.2f'), ha='center')
ax4.grid(True, alpha=0.3)

plt.tight_layout(rect=[0, 0.03, 1, 0.90])
plt.savefig('/testbed/data/report.jpg', dpi=120, bbox_inches='tight')
print('Report saved to /testbed/data/report.jpg')
print('Correlation Age vs Satisfaction:', round(np.corrcoef(ages, satisfaction)[0,1], 3))
print('Avg Satisfaction - Male:', round(avg_male_sat, 2), 'Female:', round(avg_female_sat, 2))
