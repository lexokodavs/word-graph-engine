from bs4 import BeautifulSoup
import requests
import re

with open('r.html') as f:
    soup = BeautifulSoup(f,'lxml')

with open("words.txt","w") as f:
    for match in soup.find_all('ul',class_='letter-table'):
        for element in match.find_all('li'):
            f.write(element.text + '\n')
