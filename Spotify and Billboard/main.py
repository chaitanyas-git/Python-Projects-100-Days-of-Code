from pprint import pprint

import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv
load_dotenv()

spotify_client_ID = os.environ.get("SPOTIFY_CLIENT_ID")
spotify_client_secret = os.environ.get("SPOTIFY_CLIENT_SECRET")
redirect_uri = os.environ.get("REDIRECT_URI")
username = os.environ.get("USERNAME")


auth_manager = spotipy.oauth2.SpotifyOAuth(
    client_id=spotify_client_ID,
    client_secret=spotify_client_secret,
    redirect_uri=redirect_uri,
    scope="playlist-modify-private",
    username=username,
    show_dialog=True,
    cache_path="token.txt"

     )
access_token = auth_manager.get_access_token()

current_user_id = spotipy.Spotify(auth_manager=auth_manager).current_user()["id"]
print(current_user_id)

Date = input("Which year do you want to travel to ? Type in this format YYYY-MM-DD:")
response = requests.get(url=f"https://www.billboard.com/charts/hot-100/{Date}")
webpage = response.text

soup = BeautifulSoup(webpage, "html.parser")
songs = soup.select("li ul li h3")

song_names = [song.getText().strip() for song in songs]
print(song_names)

song_uri = []
year = Date.split("-")[0]
print(year)

for song in song_names:
    result = spotipy.Spotify(auth_manager=auth_manager).search(q=f"track:{song} year:{year}", type="track")
    # pprint(result)
    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uri.append(uri)

    except IndexError:
        print(f"{song} does not exist in spotify. Skipped")
print(song_uri)

playlist = spotipy.Spotify(auth_manager=auth_manager).user_playlist_create(user=current_user_id, name=f"{Date} Billboard 100", public=False)
print(playlist)
spotipy.Spotify(auth_manager=auth_manager).playlist_add_items(playlist_id=playlist["id"],items=song_uri)


