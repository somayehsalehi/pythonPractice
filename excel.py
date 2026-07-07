# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 10:26:25 2026

@author: salehi
"""

import openpyxl
wb=openpyxl.load_workbook("1.xlsx")
ws=wb.active

print(ws["E2"].value) 