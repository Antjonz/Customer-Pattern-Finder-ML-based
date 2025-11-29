# Visualization script - creates charts from the results

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for prettier charts
sns.set_style("whitegrid")

# Load the results
print("Loading results...")
df = pd.read_csv('results_with_anomalies.csv')

# Create a figure with multiple charts
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Customer Pattern Analysis - Anomaly Detection', fontsize=16, fontweight='bold')

# Chart 1: Spending vs Frequency
ax1 = axes[0, 0]
normal = df[df['is_anomaly'] == 1]
anomaly = df[df['is_anomaly'] == -1]

ax1.scatter(normal['visit_frequency'], normal['monthly_spending'],
            alpha=0.6, label='Normal', color='blue', s=50)
ax1.scatter(anomaly['visit_frequency'], anomaly['monthly_spending'],
            alpha=0.8, label='Anomaly', color='red', s=100, marker='X')
ax1.set_xlabel('Visit Frequency (per month)')
ax1.set_ylabel('Monthly Spending ($)')
ax1.set_title('Spending vs Visit Frequency')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Chart 2: Distribution of Monthly Spending
ax2 = axes[0, 1]
ax2.hist(normal['monthly_spending'], bins=30, alpha=0.7, label='Normal', color='blue')
ax2.hist(anomaly['monthly_spending'], bins=15, alpha=0.7, label='Anomaly', color='red')
ax2.set_xlabel('Monthly Spending ($)')
ax2.set_ylabel('Number of Customers')
ax2.set_title('Distribution of Monthly Spending')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Chart 3: Average Purchase Value vs Age
ax3 = axes[1, 0]
ax3.scatter(normal['age'], normal['avg_purchase_value'],
            alpha=0.6, label='Normal', color='blue', s=50)
ax3.scatter(anomaly['age'], anomaly['avg_purchase_value'],
            alpha=0.8, label='Anomaly', color='red', s=100, marker='X')
ax3.set_xlabel('Customer Age')
ax3.set_ylabel('Average Purchase Value ($)')
ax3.set_title('Purchase Value vs Age')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Chart 4: Anomaly Score Distribution
ax4 = axes[1, 1]
colors = ['blue' if x == 1 else 'red' for x in df['is_anomaly']]
ax4.scatter(range(len(df)), df['anomaly_score'], c=colors, alpha=0.5, s=30)
ax4.axhline(y=df[df['is_anomaly'] == -1]['anomaly_score'].max(),
            color='red', linestyle='--', alpha=0.5, label='Anomaly threshold')
ax4.set_xlabel('Customer Index')
ax4.set_ylabel('Anomaly Score')
ax4.set_title('Anomaly Scores (lower = more unusual)')
ax4.legend()
ax4.grid(True, alpha=0.3)


# Show the plot
plt.show()

# Create a simple summary chart
fig2, ax = plt.subplots(figsize=(8, 6))
counts = df['is_anomaly'].value_counts()
labels = ['Normal Customers', 'Unusual Patterns']
colors_pie = ['#3498db', '#e74c3c']
explode = (0, 0.1)

ax.pie([counts[1], counts[-1]], labels=labels, autopct='%1.1f%%',
       colors=colors_pie, explode=explode, shadow=True, startangle=90)
ax.set_title('Customer Pattern Distribution', fontsize=14, fontweight='bold')

plt.show()

print("\nVisualization complete!")
