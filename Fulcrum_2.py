###### Exercise 1
gdp_growth = [0.5, 0.3, -0.2, -0.4, 0.1, 0.6, -0.1, -0.3, 0.4, 0.7]

# Calculate average gdp growth rate
total = 0
for growth in gdp_growth:
    total += growth

avg_growth_rate = total/len(gdp_growth)
print(round(avg_growth_rate, 3))

# Count how many negative quarters
negative_q = 0
for growth in gdp_growth:
    if growth < 0:
        negative_q += 1
print(negative_q)

# Identify all quarters where growth > 0.4
high_growth_quarters = []
quarter = 1

for growth in gdp_growth:
    if growth > 0.4:
        high_growth_quarters.append(quarter)
    quarter += 1

print(high_growth_quarters)



