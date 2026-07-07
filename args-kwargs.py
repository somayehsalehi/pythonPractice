# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 22:16:39 2026

@author: salehi
"""
'''
اگر نام متغیر با * شروع شود تمام چیزایی
 که براش میفرستیم را برمیدارد و به شکل tuple 
تحویل می دهد.
'''
'''def zarb(*args):
    result=1
    for num in args:
        result*=num
    print (args)
    return result

b=zarb(3,4,5,6)
print(b)'''


'''
ارسال دیکشنری 
'''
def calculate_masahat(**kwargs):
    if 'tool' in kwargs:
        return kwargs['tool']*kwargs['arz']
    if 'shoa' in kwargs:
        return kwargs['shoa']*kwargs['shoa']*3.14
    
print(calculate_masahat(tool=3,arz=2))

print(calculate_masahat(shoa=3))