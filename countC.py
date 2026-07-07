# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 20:36:40 2026

@author: salehi
"""

def countC(s,c):
    found=0
    for i in s:
        if i==c:
            found+=1
    return found


print(countC('jadi', 'a'))       