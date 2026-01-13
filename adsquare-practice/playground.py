"""
Adsquare Quiz Practice - Playground
Open sandbox for experimentation with mock AdTech data.

Run: python playground.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load small mock data (8-10 rows each)
print("Loading mock AdTech data...")
users = pd.read_csv('data/users.csv')
transactions = pd.read_csv('data/transactions.csv')
events = pd.read_csv('data/events.csv')

# Parse timestamps
transactions['timestamp'] = pd.to_datetime(transactions['timestamp'])
events['timestamp'] = pd.to_datetime(events['timestamp'])
users['signup_date'] = pd.to_datetime(users['signup_date'])

print("\n" + "="*70)
print("ADSQUARE QUIZ PRACTICE PLAYGROUND")
print("="*70)

print("\nDatasets loaded:")
print(f"  users:        {len(users)} rows")
print(f"  transactions: {len(transactions)} rows")
print(f"  events:       {len(events)} rows")

print("\nAvailable DataFrames:")
print("  users        - User demographic data (country, age, platform)")
print("  transactions - Transaction records (amount, status, payment_method)")
print("  events       - Event tracking (event_type, device_type, location)")

print("\nQuick previews:")
print("\nusers:")
print(users)

print("\ntransactions:")
print(transactions)

print("\nevents:")
print(events.head())

print("\n" + "="*70)
print("START EXPERIMENTING BELOW")
print("="*70)
print()

# EXPERIMENT HERE
# Examples:
#
# # Example 1: Revenue by country
# revenue_by_country = (
#     transactions[transactions['status'] == 'completed']
#     .merge(users, on='user_id')
#     .groupby('country')['amount']
#     .sum()
# )
# print(revenue_by_country)
#
# # Example 2: Plot events over time
# events.groupby(events['timestamp'].dt.date).size().plot()
# plt.title('Events per Day')
# plt.show()
#
# # Example 3: Filter and aggregate
# german_users = users[users['country'] == 'DE']
# print(f"German users: {len(german_users)}")
#
# # Example 4: Boolean filtering (common quiz topic!)
# # Note: Use & not 'and', and parentheses are required
# filtered = users[(users['country'] == 'DE') & (users['age'] > 30)]
# print(filtered)
#
# # Example 5: GroupBy with multiple aggregations
# agg_result = transactions.groupby('status')['amount'].agg(['sum', 'mean', 'count'])
# print(agg_result)
#
# # Example 6: Plot DataFrame (CRITICAL - from review!)
# # This plots each numeric column as a separate line
# df_for_plot = pd.DataFrame({
#     'col1': np.random.randn(10).cumsum(),
#     'col2': np.random.randn(10).cumsum(),
#     'col3': np.random.randn(10).cumsum()
# })
# plt.plot(df_for_plot)
# plt.legend(df_for_plot.columns)
# plt.title('plt.plot(df) - Each column is a line')
# plt.show()
#
# # Example 7: Datetime extraction (use .dt accessor!)
# print(transactions['timestamp'].dt.month)
# print(transactions['timestamp'].dt.dayofweek)
