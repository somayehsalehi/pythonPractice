# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 15:18:13 2026

@author: salehi
"""

import math
import random

print(math.pi)

print(math.pow(2,12))

random_number = random.randint(1, 100)
print(random_number)

temperature = random.uniform(-10, 50)  # Random float between -10°C and 50°C
print(f"Simulated temperature: {temperature:.2f}°C")

colors = ["red", "blue", "green", "yellow"]
random_color = random.choice(colors)
print(f"Randomly selected color: {random_color}")

cards = ["Ace", "King", "Queen", "Jack", "10"]
random.shuffle(cards)
print("Shuffled deck:", cards)
