# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 16:55:02 2026

@author: salehi
"""

import re
text = "Python is great"
result = re.search(r"\s", text)
print(result.start())

text='a451287965X'
r=re.fullmatch(r"\d+", text)
b=re.match(r"\d+", text)
print(r)
print(b)

import re
text = "abc 123 def 456a"
result = re.findall(r"\d+", text)
print(result)

s=re.sub(r"a", "X", text)
print(s)