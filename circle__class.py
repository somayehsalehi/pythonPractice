# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 12:21:23 2026

@author: salehi
"""
class Circle():
    pi=3.14
    def __init__(self,r):
        self.r=r
        
    def masahat(self):
        m=self.r* Circle.pi*self.r
        return m
        
c1=Circle(5)
print(c1.masahat())
              
class Person:
    def say_hello(self):
        return "Hello!"

p = Person()
print(p.say_hello())