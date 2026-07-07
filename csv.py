# -*- coding: utf-8 -*-
"""
Created on Mon Jul  6 17:12:54 2026

@author: salehi
"""

import csv
my_file=open('/python/practice/1.csv',encoding='utf-8')

readfile=csv.reader(my_file)

'''for line in readfile:
    print(line)'''


out_file=open('/python/practice/1.csv',mode='w',newline='')
csv_writer=csv.writer(out_file,delimiter='|')
csv_writer.writerow('1')



lines=list(readfile)
for line in lines:
     print(line[0])