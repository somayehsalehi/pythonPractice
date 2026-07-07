# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 19:09:00 2026

@author: salehi
"""

def division(a,b):
    try:
        return a/b
    except Exception as e:
        print(f'error handle e:{e}')
        



print(division(1,3))
print(division(1,0))
