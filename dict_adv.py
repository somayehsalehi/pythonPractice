# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 15:20:26 2026

@author: salehi
"""

d={f"k{x}":x*2 for x in range(10)}


for i in d.values():
    print(i)

for i in d.items():
    print(i)

for i in d.keys():
    print(i)
    
    
    data = {"a": 1, "b": 2, "c": 3}
new_data = {key: value * 2 for key, value in data.items() if value % 2 != 0}
print(new_data)