# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 11:37:54 2026

@author: salehi
"""
'''
self به خود اینستنس اشاره میکند که یک نمونه ساختیم یعنی به mybook اشاره می کند
'''
class Book():
    def __init__(self,page):
        self.pages=page
        
mybook=Book(540)

print (mybook.pages )       


class Person:
    def __init__(self, name):
        self.name = name

p = Person("Ali")
print(p.name)