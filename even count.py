# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 20:13:07 2026

@author: salehi
"""

def even(nums):
    count=0
    for n in nums:
        if n % 2 == 0:
            count+=1
    return count
     
res=even([1,2,3,4,5,6,7,8,9])

print (f'the number of {res}' )
