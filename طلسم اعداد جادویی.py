# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 11:44:41 2026

@author: salehi
"""

number= int(input('عدد مورد نظر خود را وارد نمایید'))

if number%3==0 and number%5==0:
    print("افسانه ای")
elif number%3==0:
    print("جادویی")
elif number%5==0:
    print("نفرین شده")
else:
    print("معمولی")
    