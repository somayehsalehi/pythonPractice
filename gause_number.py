# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 21:27:18 2026

@author: salehi
"""

import random

computer_number=random.randint(1, 10)
print (computer_number)

def check():
    
    win=False
    while (not win):
      number=input('your guess is wrong please try again:')
      if computer_number==int(number):
         win =True          
      pass 
    print('congragulation you are win')
    
check()