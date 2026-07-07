# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 11:19:45 2026

@author: salehi
"""

x=[1,2.5,3,5.1,4.8,8]

def is_float(x):
    return not x==int (x)


result=list(filter(is_float, x))
print(result)


result1=list(filter(lambda x: x!=int(x), x))
print(result1)


multiply = lambda x, y: x * y
print(multiply(3, 4))
