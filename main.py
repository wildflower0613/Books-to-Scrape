import csv
import requests
from bs4 import BeautifulSoup
URL = "https://books.toscrape.com/catalogue/set-me-free_988/index.html"
page= requests.get(URL)
soup = BeautifulSoup(page.content, 'html.parser')
table = soup.find("table",class_="table table-striped")
extract = table.find("tbody")
count = 0
data= list()
rows = table.find_all("tr")
for row in rows:
        key = row.find("th").text.strip()
        value = row.find("td").text.strip()
        data.append([key, value])
title = soup.find("h1").text.strip()
rating = soup.find_all("p", class_="star-rating Five")
proddescript= soup.find("p", attrs={'class' : None}).get_text()
book_image= soup.find_all("img", limit=1)
category=soup.find("a", string= "Young Adult").get_text()
book_dict= dict(data)
book_dict["title"] = title
book_dict["rating"] = rating
book_dict["product description"] = proddescript
book_dict["book image"]= book_image
book_dict["category"] = category
headers = list(book_dict.keys())
row = list(book_dict.values())


with open('booksnew.csv', 'a', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(headers)
    writer.writerow(row)
print(data)
print(title)
print(rating)
print(proddescript)
print(book_image)
print(category)























