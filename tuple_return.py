# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 20:53:09 2026

@author: salehi
"""

donations={
    "sahar":20,
    "sima":10,
    "ali":30,
    "hamid":12
    }

def donate(dona):
    person=''
    ang=0
    total=0
    count=0
    max_dona=0
    for name,amount in dona.items():
        total+=amount
        count+=1
        if amount>max_dona:
            max_dona=amount
            person=name
    
    avg=total/count
    return avg,total,person
    
    
avg,total,max_person=donate(donations)
print(f'total donations is:{total}',
      f'the avarage of donation is{avg}',
      f'{max_person} donate the most value',
      sep='\n')    