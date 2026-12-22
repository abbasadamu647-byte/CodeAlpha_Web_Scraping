import pandas as pd

# Load data
df = pd.read_csv("books.csv")

# Check data
print("Shape:", df.shape)
print(df.head())
print(df.info())
print("Missing values:")
print(df.isnull().sum())

# Clean Price column - remove £ and convert to float
df["Price"] = df["Price"].astype(str).str.replace("£", "", regex=False).astype(float)

# Clean Rating column - convert words to numbers
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating"] = df["Rating"].replace(rating_map)
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# Remove duplicates and missing values
df = df.drop_duplicates()
df = df.dropna()

# EDA - Basic statistics
print("\nPrice Statistics:")
print(df["Price"].describe())
print("\nAverage Price:", df["Price"].mean())
print("Most Expensive Book:", df.loc[df["Price"].idxmax(), "Title"])
print("Cheapest Book:", df.loc[df["Price"].idxmin(), "Title"])

print("\nRating Counts:")
print(df["Rating"].value_counts().sort_index())
print("\nAverage Rating:", df["Rating"].mean())

# Save cleaned data
df.to_csv("books_cleaned.csv", index=False)
print("\nDone! Cleaned data saved to books_cleaned.csv")
