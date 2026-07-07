# -*- coding: utf-8 -*-
"""
Created on Mon Jul  6 13:18:07 2026

@author: salehi
"""

from PIL import Image



img=Image.open("/python/practice/1.png")

for i in range(100):
    for j  in range(100):
        img.putpixel((100+i,100+j), (255,0,0))
img.show()