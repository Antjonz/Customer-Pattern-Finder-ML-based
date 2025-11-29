# Customer Pattern Finder - Main Script
# This uses machine learning to find unusual customer behavior

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
import warnings
warnings.filterwarnings('ignore')

# Load the customer data
print("Loading customer data...")
df = pd.read_csv('sample_customers.csv')
print(f"Loaded {len(df)} customers\n")

# Show what data we have
print("Data preview:")
print(df.head())
print("\nData statistics:")
print(df.describe())

# Prepare data for ML
features = ['monthly_spending', 'visit_frequency', 'avg_purchase_value', 'age']
X = df[features]

# Scale the data so all features are treated equally
print("\n--- Starting ML Analysis ---")
print("Scaling the data...")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Use Isolation Forest to find anomalies
# contamination=0.1 means we expect about 10% to be unusual
print("Training the AI model (Isolation Forest)...")
model = IsolationForest(contamination=0.1, random_state=42)
predictions = model.fit_predict(X_scaled)

# Add predictions to dataframe
# -1 means anomaly, 1 means normal
df['is_anomaly'] = predictions
df['anomaly_score'] = model.score_samples(X_scaled)

# Separate normal and anomalous customers
normal_customers = df[df['is_anomaly'] == 1]
anomalies = df[df['is_anomaly'] == -1]

# Show results
print("\n=== RESULTS ===")
print(f"Normal customers: {len(normal_customers)}")
print(f"Unusual patterns found: {len(anomalies)}")

print("\n--- Unusual Customers Detected ---")
print(anomalies[['customer_id', 'monthly_spending', 'visit_frequency',
                  'avg_purchase_value', 'age']].to_string(index=False))

# Save results to a file
df.to_csv('results_with_anomalies.csv', index=False)
print("\nResults saved to 'results_with_anomalies.csv'")

# Give some insights
print("\n--- Insights ---")
avg_normal_spending = normal_customers['monthly_spending'].mean()
avg_anomaly_spending = anomalies['monthly_spending'].mean()

print(f"Average normal customer spending: ${avg_normal_spending:.2f}/month")
print(f"Average anomalous customer spending: ${avg_anomaly_spending:.2f}/month")

high_spenders = anomalies[anomalies['monthly_spending'] > avg_normal_spending * 2]
low_spenders = anomalies[anomalies['monthly_spending'] < avg_normal_spending * 0.3]
frequent_visitors = anomalies[anomalies['visit_frequency'] > normal_customers['visit_frequency'].mean() * 2]

if len(high_spenders) > 0:
    print(f"\n{len(high_spenders)} high-value customers detected (VIP potential!)")
if len(low_spenders) > 0:
    print(f"{len(low_spenders)} low-engagement customers detected (at-risk)")
if len(frequent_visitors) > 0:
    print(f"{len(frequent_visitors)} very frequent visitors detected (loyal customers)")

print("\nDone! Run 'visualize.py' to see charts.")
