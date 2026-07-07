# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 11:08:40 2026

@author: salehi
"""

'''
map 
یک فانگشن را روی تمام اجزای لیست اجرا می کند
filter
اجزای لیست را فیلتر میکند در واقع یک سری را حذف میکند
'''

def tavan_2(x):
    return x**2

x=[2,3,5,1,8,9]

tavan=map(tavan_2, x)

'''
شبیه quarable است و بعد از اینکه به لیست تبدیل کردیم اجرا می شود.
'''
print(list(tavan))

'''
map نیاز به یک فانگشن دارد 
قبلا آن را با نام tavan_2  تعریف کردیم و به مپ دادیم 
در توابع ناشناس اسم نمی دهیم و فقط اول آن یک lambda قرار می دهیم
'''

tavn2=map(lambda x:x**2, x)
print(list(tavn2))