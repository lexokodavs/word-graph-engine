from curl_cffi import requests
from bs4 import BeautifulSoup
import re

url = "https://scrabble.collinsdictionary.com/word-lists/four-letter-words-in-scrabble/"
r = requests.get(url, impersonate = "chrome")

with open("r.html","w") as f:
    f.write(r.text)
