import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = []
for book in soup.find_all("article", class_="product_pod"):
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text.replace("£", "")
    rating = book.p["class"][1]
    books.append({"Title": title, "Price": price, "Rating": rating})

df = pd.DataFrame(books)
df.to_csv("books.csv", index=False)

print(f"Total books scraped: {len(df)}")
print(df.head(10))
print("Saved as books.csv")
