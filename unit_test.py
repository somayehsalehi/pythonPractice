# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 20:38:50 2026

@author: salehi
"""

import unittest
from countC import countC

class TestCountC(unittest.TestCase):
    def test_simple(self):
        c='a'
        s='jadi'
        self.assertEqual(countC(s,c), 1)
        
if __name__=='__main__':
    unittest.main()
