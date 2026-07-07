# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 20:26:36 2026

@author: salehi
"""

def has_even(nums):
    for num in nums:
        if num % 2==0:
            return True
    return False
    
res=has_even([9,45,1,6,8])    
print(res)