# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 20:52:33 2026

@author: salehi
"""
'''
پاس دادن یک تابع به عنوان پارامتر
'''
def add(a,b):
    return a+b

def calculate(a,b,f):
    return f(a,b)

print(calculate(5, 6, add))

'''
تابع های تو در تو
'''
def calc(a,b,func):
    def add(a,b):
        return a+b
    def zarb(a,b):
        return a*b
    if func=='add':
       return add(a, b)
    if func=='zarb':
       return zarb(a,b)
   
print(calc(5,4,'add'))
       
