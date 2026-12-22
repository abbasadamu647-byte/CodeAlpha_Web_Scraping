import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("books.csv")
df["Price"] = df["Price"].astype(str).str.replace("£", "", regex=False).astype(float)

rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating"] = df["Rating"].replace(rating_map)
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# Chart 1 - Price Distribution
plt.figure()
plt.hist(df["Price"], bins=5, color="orange", edgecolor="black")
plt.title("Price Distribution of Books")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("task3_price_distribution.png")
plt.close()

# Chart 2 - Price vs Rating
plt.figure()
plt.scatter(df["Rating"], df["Price"], color="purple")
plt.title("Price vs Rating")
plt.xlabel("Rating (Stars)")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("task3_price_vs_rating.png")
plt.close()

# Chart 3 - Top 10 Most Expensive Books
top10 = df.sort_values("Price", ascending=False).head(10)
plt.figure(figsize=(10, 5))
plt.barh(top10["Title"], top10["Price"], color="red")
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.tight_layout()
plt.savefig("task3_top10_expensive.png")
plt.close()

print("Done! 3 charts saved!")
