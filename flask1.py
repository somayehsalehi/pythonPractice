# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 11:41:06 2026

@author: salehi
"""

'''
ارسال دیتا از سرور به جایی که درخواست داده شده
'''
from flask import Flask

app=Flask(__name__)
@app.route('/')
def home():
    return 'Hello World'
if __name__=='main':
    app.run()



