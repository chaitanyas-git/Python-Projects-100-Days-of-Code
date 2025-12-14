import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"


# Write your code below this line 👇

response = requests.get(url=URL)
webpage = response.text


soup = BeautifulSoup(webpage, "html.parser")

movie_title = soup.find_all(name="h3", class_="title")
all_titles = [titles.getText() for titles in movie_title]
ordered_list = all_titles[::-1]
print(all_titles)
print(ordered_list)

with open("movies.txt", "w", encoding="UTF-8") as file:
    for titles in ordered_list:
        file.write(f"{titles}\n")

