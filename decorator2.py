# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 11:24:16 2026

@author: salehi
"""

def run_on_zoj(f):
    def wrapper():
        import datetime
        now=datetime.datetime.now()
        minute=now.minute
        if minute % 2==0:
             f()
        else:
            print('hissss')
    return wrapper
 
@run_on_zoj
def say_hello():
    print('hi i am somayeh')
    
@run_on_zoj
def say_bye():
    print('By somayeh')
    
say_hello()
say_bye()