# -*- coding: utf-8 -*-
"""
Created on Thu Jul  2 21:44:32 2026

@author: salehi
"""

'''def hello():
    print("Hello, World!")
hello()'''

'''def great():
    name=input('please enter your name:')
    return name

res=great()
print(f'hello {res}')'''

'''def is_positive(num):
    number=int(num)
    if number >=0:
        return True
    return False

num=input('enter number:')
print (f'{is_positive(num)}')'''

'''def sum_of_squares (num1,num2):
    
    result=int(num1)**2+ int(num2)**2
    return result

number1=input('enter number1:')
number2=input('enter number2:')
print(sum_of_squares(number1, number2))'''

def is_greater(a,b):
    if a>b:
        return True
    return False


a, b = map(int, input("دو عدد وارد کنید: ").split())
print(f'{is_greater(a,b)}')

print(a)
print(b)