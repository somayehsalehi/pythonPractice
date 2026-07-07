# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 11:15:02 2026

@author: salehi
"""

import requests
import json

api_url='http://api.open-notify.org/astros.json'
response=requests.get(api_url)

json_data=response.json()

print(json_data)

for  this_person in json_data['people']:
    print(this_person['name'])
    
    
