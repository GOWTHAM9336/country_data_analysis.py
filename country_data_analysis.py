# country_data_analysis.py

import requests
import pandas as pd

# Task 1 — Fetch and Validate the Response

print("=== Task 1: Fetch and Validate the Response ===")

url = "https://restcountries.com/v3.1/all"

try:
    response = requests.get(url)
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print("Total number of countries retrieved:", len(data))
    else:
        print("Error: Failed to fetch data from API")
        exit()

except Exception as e:
    print("Exception occurred:", str(e))
    exit()

# Task 2 — Extract and Display Key Fields

print("\n=== Task 2: Extract and Display Key Fields ===")

country_list = []

for country in data:
    name = country.get("name", {}).get("common", "N/A")
    population = country.get("population", 0)
    region = country.get("region", "N/A")
    area = country.get("area", 0)

    country_list.append({
        "common_name": name,
        "population": population,
        "region": region,
        "area": area
    })

# Create DataFrame
df = pd.DataFrame(country_list)

print("\nFirst 10 rows of the dataset:")
print(df.head(10))

# Task 3 — Summarize the Data

print("\n=== Task 3: Data Summary ===")

# Region with highest population
region_population = df.groupby("region")["population"].sum()
highest_region = region_population.idxmax()
highest_population = region_population.max()

# Country with largest area
largest_country = df.loc[df["area"].idxmax()]

# Print results
print("\nRegion with Highest Total Population:")
print(f"{highest_region} (Population: {highest_population})")

print("\nCountry with Largest Area:")
print(f"{largest_country['common_name']} (Area: {largest_country['area']})")
