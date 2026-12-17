import unittest
from metrics import summarize

class MetricsTest(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(summarize([{'leads':'10','sales':'2','spend':'100'}]),
                         {'leads':10,'sales':2,'spend':'100','conversion_pct':'20.00','cpl':'10.00','cpa':'50.00'})
    def test_empty(self):
        self.assertIsNone(summarize([])['cpa'])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            summarize([{'leads':'1','sales':'2','spend':'5'}])
