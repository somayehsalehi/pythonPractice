# -*- coding: utf-8 -*-
"""
Created on Mon Jul  6 10:35:10 2026

@author: salehi
"""

import requests
import bs4

r=requests.get("https://www.uva.nl/shared-content/uva/en/news/professor-appointments/2015/12/nicolette-de-keizer-professor-of-medical-informatics.html")


data=r.text
soup=bs4.BeautifulSoup(data)
'''print(soup.select('title'))
print(soup.findAll("p"))'''

from bs4 import BeautifulSoup
html = "<html><body><h1>Hello</h1></body></html>"
soup1 = BeautifulSoup(html, "html.parser")
print(soup1.h1.text)