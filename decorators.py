# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 11:11:57 2026

@author: salehi
"""

def run_on_zoj(f):
    import datetime
    now=datetime.datetime.now()
    minute=now.minute
    if minute % 2==0:
        return f()
    else:
        print('hissss')
        
def say_hello():
    print('hi i am somayeh')
    
def say_bye():
    print('By somayeh')
    
run_on_zoj(say_hello)
run_on_zoj(say_bye)
        