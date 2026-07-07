# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 15:00:22 2026

@author: salehi
"""

s=set()
s={1,2,3}
print(s)
s.add(4)
print(s)
s.remove(4)
print(s)
s1=s.copy()
s1.add('s1')
s1.remove(1)
print(s1)
print(s.difference(s1))
print(s.intersection(s1))
print(s.union(s1))
s.update(s1)
print(s)

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}
C = A.symmetric_difference(B)
print(C)