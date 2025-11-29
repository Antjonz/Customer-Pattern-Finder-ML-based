# This script generates sample customer data for testing
import pandas as pd
import numpy as np

# Set random seed so we get the same data every time
np.random.seed(42)

# Number of customers to generate
num_customers = 200

# Generate normal customer data
customer_ids = [f"CUST{i:04d}" for i in range(num_customers)]

# Most customers spend between $50-500 per month
monthly_spending = np.random.normal(250, 100, num_customers)

# Most customers visit 2-8 times per month
visit_frequency = np.random.poisson(5, num_customers)

# Average purchase is around $40-60
avg_purchase = monthly_spending / (visit_frequency + 1)

# Customer age between 18-70
age = np.random.randint(18, 71, num_customers)

# Create some anomalies (unusual patterns)
anomaly_indices = np.random.choice(num_customers, 10, replace=False)

for idx in anomaly_indices:
    choice = np.random.randint(0, 3)
    if choice == 0:
        # Very high spending
        monthly_spending[idx] = np.random.uniform(1000, 2000)
    elif choice == 1:
        # Very low spending
        monthly_spending[idx] = np.random.uniform(5, 20)
    else:
        # Very high frequency
        visit_frequency[idx] = np.random.randint(20, 30)

# Recalculate average purchase after adding anomalies
avg_purchase = monthly_spending / (visit_frequency + 1)

# Create the dataframe
df = pd.DataFrame({
    'customer_id': customer_ids,
    'monthly_spending': monthly_spending.round(2),
    'visit_frequency': visit_frequency,
    'avg_purchase_value': avg_purchase.round(2),
    'age': age
})

# Save to CSV
df.to_csv('sample_customers.csv', index=False)
print(f"Generated {num_customers} customer records!")
print(f"Saved to 'sample_customers.csv'")
print("\nFirst few rows:")
print(df.head())
