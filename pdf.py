# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 10:11:53 2026

@author: salehi
"""

import PyPDF2
reader=PyPDF2.PdfReader("1.pdf")


text = reader.pages[0].extract_text()
print(text)

