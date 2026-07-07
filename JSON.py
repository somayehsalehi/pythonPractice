# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 10:43:13 2026

@author: salehi
"""

import json
'''
مدل json
'''
data={'name':'somayeh','age':36,'fun':'bicycle'}
json.dumps(data)

'''
مدل پایتون
'''
d='{"name":"somayeh","age":36,"fun":"bicycle"}'
new_data=json.loads(d)

print(new_data['age'])

