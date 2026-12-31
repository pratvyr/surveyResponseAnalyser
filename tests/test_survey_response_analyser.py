import unittest
from survey_response_analyser import *
class T(unittest.TestCase):
 def test_nps_all_promoters(self): self.assertEqual(nps([9,10]),100)
 def test_nps_all_detractors(self): self.assertEqual(nps([0,6]),-100)
 def test_nps_empty(self): self.assertRaises(ValueError,nps,[])
 def test_likert_mean(self): self.assertEqual(analyse()["likert_mean"],3.8)
 def test_theme_battery(self): self.assertEqual(analyse()["themes"]["battery"],2)
 def test_segments(self): self.assertIn("student",analyse()["segments"])
 def test_empty(self): self.assertRaises(ValueError,analyse,[])
if __name__=="__main__": unittest.main()
