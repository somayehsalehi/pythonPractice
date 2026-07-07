# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 20:29:08 2026

@author: salehi
"""
def max(nums):
    max_number=0
    for num in nums:
        if num>max_number:
            max_number=num
    return max_number

res=max([4,8,2,65,7,15,96])
print(f'Max of Numbers is {res}')         