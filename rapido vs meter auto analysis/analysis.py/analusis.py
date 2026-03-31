import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('dataset.csv')

# Explore
print(df.shape)
print(df.dtypes)
print(df.isnull().sum())

# Clean — keep only completed Auto rides
df = df[df['Status'] == 'Completed']
df = df[df['Ride_Type'] == 'Auto']

print(df.shape)  

# Calculate savings (positive = Rapido cheaper, negative = Rapido costlier)
# rapido savings = meter fare - rapido fare
df['Savings'] = df['Meter_Auto_Fare'] - df['Amount']

# Calculate % difference (positive = Rapido costlier)
df['Pct_Diff'] = ((df['Amount'] - df['Meter_Auto_Fare']) / df['Meter_Auto_Fare'] * 100)

print(df[['Location', 'Amount', 'Meter_Auto_Fare', 'Savings', 'Pct_Diff']])


# Average fares
avg_rapido = df['Amount'].mean()
avg_meter = df['Meter_Auto_Fare'].mean()

# How many rides was Rapido cheaper?
rapido_cheaper = (df['Savings'] > 0).sum()
rapido_costlier = (df['Savings'] < 0).sum()

print(f'Avg Rapido Fare: Rs.{avg_rapido:.1f}')
print(f'Avg Meter Fare:  Rs.{avg_meter:.1f}')
print(f'Rapido cheaper in: {rapido_cheaper} rides')
print(f'Rapido costlier in: {rapido_costlier} rides')

# Group by location and find average % difference
location_summary = df.groupby('Location')['Pct_Diff'].mean().sort_values()

print(location_summary.round(1))


plt.figure(figsize=(6, 4))
plt.bar(['Rapido Auto', 'Meter Auto'], [avg_rapido, avg_meter],
        color=['#FFD600', '#1A73E8'], width=0.5)
plt.title('Average Fare: Rapido vs Meter Auto')
plt.ylabel('Fare (Rs.)')
plt.savefig('chart1_avg_fare.png')
plt.show()


# Bar chart — Savings per ride
plt.figure(figsize=(8, 4))
savings_sorted = df['Savings'].sort_values()
colors = ['green' if s > 0 else 'red' for s in savings_sorted]
plt.bar(range(len(df)), savings_sorted, color=colors)
plt.axhline(0, color='black', linewidth=1)
plt.title('Savings per Ride (Positive = Rapido Cheaper)')
plt.ylabel('Savings (Rs.)')
plt.xticks([])
plt.savefig('chart2_savings.png')
plt.show()
print('Chart saved!')


# Horizontal bar chart — Location wise % difference
plt.figure(figsize=(8, 5))
colors = ['green' if v < 0 else 'red' for v in location_summary]
plt.barh(location_summary.index, location_summary, color=colors)
plt.axvline(0, color='black', linewidth=1)
plt.title('Rapido % Overpay by Location')
plt.xlabel('% Difference vs Meter Fare')
plt.tight_layout()
plt.savefig('chart3_location.png')
plt.show()
print('Chart saved!') 
