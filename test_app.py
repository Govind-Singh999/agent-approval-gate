import unittest
from app import *

class ProjectTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(run({'allowed':['send'],'requires_approval':['send'],'actions':[{'id':'1','action':'send'}]})[0]['status'],'approval_required')
    def test_case_2(self):
        self.assertEqual(run({'actions':[{'id':'1','action':'send'}]})[0]['status'],'denied')
