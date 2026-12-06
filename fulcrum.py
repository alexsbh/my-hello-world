import numpy as np
import pandas as pd
from scipy import stats

########### Exercise 1
inflation = [0.2, 0.4, -0.1, 0.3, 0.7, 0.5, -0.2, 0.1, 0.4, 0.6, 0.3, 0.2]

# Average inflation rate
total = 0
number = len(inflation)
for i in inflation:
    total += i

average_inflation_rate = total/number
print(average_inflation_rate)

# Months with inflation > 0.3
total_months = 0
for i in inflation:
    if i > 0.3:
        total_months += 1

print(total_months)

# Only positive values
positive_inflation = []
for i in inflation:
    if i > 0:
        positive_inflation.append(i)

print(positive_inflation)

# Maximum value
max_value = inflation[0]
for i in inflation:
    if i > max_value:
        max_value = i

print(max_value)

######### Exercise 2
bond_yields = {
    "US": 4.25,
    "UK": 4.10,
    "Germany": 2.75,
    "France": 3.20,
    "Italy": 3.85
}

# Country with the highest yield
highest_country = max(bond_yields, key=bond_yields.get)
print(highest_country)

# New dictionary with only countries above 3.5
high_countries = {}
for country, rate in bond_yields.items():
    if rate > 3.5:
        high_countries[country] = rate

print(high_countries)

# Spread vs Germany
germany = bond_yields["Germany"]
spreads = {}
for country, rate in bond_yields.items():
    spreads[country] = round(germany - rate, 2)

print(spreads)

########### Exercise 3

returns = np.array([
    0.012, -0.008, 0.015, 0.004, -0.021,
    0.009, 0.011, -0.003, 0.007, 0.014
])

# Mean return
mean_returns = np.mean(returns)
print(round(mean_returns,5))

# Standard deviation
std_returns = np.std(returns, ddof=1)
print(round(std_returns, 4))

# All negative returns
negative_returns = returns[returns < 0]
print(negative_returns)

# Count observations greater than the mean
greater_than_mean = returns[returns > mean_returns]
print(greater_than_mean)
print(len(greater_than_mean))

# Array with positive returns as 1 and negative returns as 0
new_array = np.where(returns > 0, 1, 0)
print(new_array)

########## Exercise 5

data = {
    "country": ["US", "UK", "Germany", "France", "Italy", "Japan"],
    "growth": [2.4, 1.1, 0.3, 0.8, 0.6, 1.5],
    "inflation": [2.8, 3.1, 2.2, 2.5, 1.9, 2.7],
    "policy_rate": [4.0, 3.75, 2.0, 2.0, 2.0, 0.5]
}

df = pd.DataFrame(data)

# Average inflation rate
avg_inflation = df["inflation"].mean()
print(round(avg_inflation, 2))

# Array with only countries with inflation > 2.5
high_inflation = df["inflation"] > 2.5
countries_high_inflation = df[high_inflation]
print(countries_high_inflation)

# Add new column for real rate
df["real_rate"] = df["policy_rate"] - df["inflation"]
print(df)

# Sort from lowest to highest real rate values
df_sorted = df.sort_values(by="real_rate", ascending=True)
print(df_sorted)

# Country name with the lowest real rate
country_lowest = df.loc[df["real_rate"].idxmin(), "country"]
print(country_lowest)

########## Exercise 5

returns = [
    0.01, 0.02, -0.01, -0.03, 0.015,
    0.005, -0.02, 0.01, 0.025, -0.005
]

# Create a function that returns a dictionary

def downside_stats(returns):
    arr = np.asarray(returns)

    mean_rt = float(np.mean(arr))
    worst_return = float(np.min(arr))
    negative_days = float(np.sum(arr < 0))
    negative_share = float(negative_days/len(arr))

    return {
        "mean": mean_rt,
        "worst_return": worst_return,
        "negative_days": negative_days,
        "negative_share": negative_share
    }

print(downside_stats(returns))

######## Exercise 6

rates = [2.5, 3.0, 4.0, 3.5]
rates_above = []

for i in rates:
    if i > 3:
        rates_above.append(i)

print(rates_above)




