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

# -- Adjustable criteria --
# Change these variables to adjust your filters:
max_minimum_nights = 7            # e.g., set to 5 to require at most 5 nights
min_reviews_per_month = 0.5       # e.g., set to 1.0 for at least 1 review per month
required_availability_days = 365  # e.g., set to 180 for half-year availability

criteria = (
    (df_filtered["minimum_nights"] <= max_minimum_nights) &
    (df_filtered["reviews_per_month"] >= min_reviews_per_month) &
    (df_filtered["availability_365"] == required_availability_days)
)
matching_listings = df_filtered[criteria]

# Display the number of listings and first few entries
print(f"Listings matching criteria: {matching_listings.shape[0]}")
print(matching_listings.head())