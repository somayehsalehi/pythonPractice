# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 15:40:44 2026

@author: salehi
"""

import itertools as it
a=it.cycle([1,2,3])
 
print(next(a))
print(next(a))
print(next(a))

nums=[1,2,3,4]

d=list(it.combinations(nums,2))
for i in d:
    print(i)
    
e=list(it.accumulate(nums))
for i in e:
    print(i)
    
    
import itertools

numbers = [1, 2, 3]
result = list(itertools.permutations(numbers, 2))
print(result)

numbers = [1, 2, 3]
result = list(itertools.combinations(numbers, 2))
print(result)