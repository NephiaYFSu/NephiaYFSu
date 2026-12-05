import unittest
import pandas as pd
from analyze_public import ROOT, compare_arms, summarize_cart

class PublicDataTests(unittest.TestCase):
    def test_published_counts(self):
        a,b,s=compare_arms(pd.read_csv(ROOT/"data/hillstrom_published_counts.csv"))
        self.assertEqual(a.customers.sum(),64000)
        self.assertEqual(a.buyers.sum(),578)
        self.assertAlmostEqual(b.lift_pp.iloc[1],.6805006519615695)
        self.assertTrue((b.p_holm<.05).all())
        self.assertAlmostEqual(s["srm_p"],.9036929575604196)
    def test_invalid_counts(self):
        t=pd.read_csv(ROOT/"data/hillstrom_published_counts.csv")
        t.loc[0,"buyers"]=999999
        with self.assertRaises(ValueError): compare_arms(t)
    def test_cart(self):
        t=summarize_cart(pd.read_csv(ROOT/"data/ga4_published_cart_summary.csv"))
        self.assertEqual(t.cart_sessions.sum(),2745)
        self.assertEqual(t.country.iloc[0],"Canada")
        self.assertAlmostEqual(t.loc[t.country=="India","checkout_gap_vs_us_pp"].iloc[0],-5.7)
if __name__=="__main__": unittest.main()
