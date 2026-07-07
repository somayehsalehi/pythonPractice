# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 11:37:09 2026

@author: salehi
"""

import time

# دکوراتور محاسبه زمان اجرا
def calculate_time(func):
    def wrapper(n):
        start_time = time.time()

        result = func(n)

        end_time = time.time()
        print("Execution Time:", end_time - start_time, "seconds")

        return result
    return wrapper


@calculate_time
def create_list(n):
    return list(range(1, n + 1))


n = int(input())
result = create_list(n)

print(result)