# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 20:37:19 2026

@author: salehi
"""
def has_odd(num):
    if num % 2 !=0:
        return True
    return False


def get_odds(nums):
    odds_num=[]
    for num in nums:
        if has_odd(num):
            odds_num.append(num)
    return odds_num        
    

res= get_odds([4,9,5,8,2,3,6,7,45,18,])
print(f'the odd numbers are {res}')