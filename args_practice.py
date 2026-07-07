# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 22:42:27 2026

@author: salehi
"""

'''def  sum_numbers(*args):
    sum=0
    for num in args:
        sum+=num
        
    return sum

result=sum_numbers(5,6,4,8,7,2,3,5)
print(result)'''

'''def is_even(num):
    if num % 2==0:
        return True
    return False

def  pick_evens(*args):
    list_even=[]
    for num in args:
        if is_even(num):
            list_even.append(num)
    return list_even

result=pick_evens(4,5,8,2,6,9,7,1,0)
print(result)     '''   
            
def skyline(*args):
    max=0
    for num in args:
        if num>max:
            max=num
    return max

result= skyline(48,59,42,53,75,65,15)
print(result)        
            