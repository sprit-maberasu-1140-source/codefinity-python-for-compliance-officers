import pandas as pd
import matplotlib.pyplot as plt

# Hardcoded transaction data
data = {
    "id": [1, 2, 3, 4, 5, 6, 7, 8],
    "amount": [1200, 500, 3200, 1500, 700, 2200, 4000, 800],
    "account_id": ["A01", "A02", "A01", "A03", "A02", "A01", "A03", "A02"]
}
df = pd.DataFrame(data)

# Write your code here
total_amount   = int(df["amount"].sum())
average_amount = float(df["amount"].mean())
max_amount     = int(df["amount"].max())

account_totals = df.groupby("account_id")["amount"].sum()

mean_amount       = df["amount"].mean()
std_amount        = df["amount"].std()
anomaly_threshold = mean_amount + 2 * std_amount
anomalies         = df[df["amount"] > anomaly_threshold]

# Print statements for results
print("Total transaction amount:", total_amount)
print("Average transaction amount:", average_amount)
print("Maximum transaction amount:", max_amount)
account_totals.plot(kind="bar", title="Total Transaction Amounts per Account")
plt.xlabel("Account ID")
plt.ylabel("Total Amount")
plt.tight_layout()
plt.show()
print("Transactions above anomaly threshold (2 std dev):")
print(anomalies)