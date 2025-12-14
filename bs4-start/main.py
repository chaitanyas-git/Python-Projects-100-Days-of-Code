from bs4 import BeautifulSoup
import requests

response = requests.get("https://appbrewery.github.io/news.ycombinator.com/")

response = requests.get("https://news.ycombinator.com/news")

yc_webpage = response.text

soup = BeautifulSoup(yc_webpage, "html.parser")

articles = soup.find_all("span", class_="titleline")
article_text = []
article_link = []
for article_tag in articles:
    text = article_tag.getText()
    article_text.append(text)
    link = article_tag.find(name="a").get("href")
    article_link.append(link)

article_upvotes = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]

largest_number = max(article_upvotes)
largest_number_index = article_upvotes.index(largest_number)

print(article_text)
print(article_link)
print(article_upvotes)
print(f"largest number: {largest_number} & largest_number_index: {largest_number_index} \n"
      f"Article: {article_text[largest_number_index]}\n"
      f"Article link: {article_link[largest_number_index]}")


























# with open("website.html", "r", encoding="utf-8") as file:
#     content = file.read()
#
# soup = BeautifulSoup(content, "html.parser")
# print(soup.title)
#
# paragraph = soup.find_all("p")
# print(paragraph)
#
# paragraph_anchors = soup.find_all(selectors="p a")
# print(paragraph_anchors)
#
# h3_headings = soup.find_all("h3", class_="heading")
# print(h3_headings)
#
# name = soup.select_one(selector="#name")
# print(name.getText())
#
# all_anchor_tags = soup.find_all("a")
# for tag in all_anchor_tags:
#     print(tag.getText())
#     print(tag.get("href"))