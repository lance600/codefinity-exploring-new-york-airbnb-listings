import pandas as pd

df = pd.read_csv("airbnb.csv")

# Identify and remove rows with any missing values
df_clean = df.dropna()

# Remove unnecessary columns
columns_to_remove = [
    "id",
    "name",
    "host_id",
    "host_name",
    "last_review",
    "calculated_host_listings_count"
]
df_reduced = df_clean.drop(columns=columns_to_remove)

# Filter listings priced below $1000
df_filtered = df_reduced[df_reduced["price"] < 1000]

# 1. Minimum nights ≤ 7
# 2. Reviews per month ≥ 0.5
# 3. Availability all year (365 days)
criteria = (
    (df_filtered["minimum_nights"] <= 7) &
    (df_filtered["reviews_per_month"] >= 0.5) &
    (df_filtered["availability_365"] == 365)
)
matching_listings = df_filtered[criteria]

# Show the listings that match all criteria
print(matching_listings)