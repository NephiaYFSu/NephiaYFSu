import unittest
import numpy as np
import pandas as pd
from toolkit import *

class ToolkitTests(unittest.TestCase):
    def test_seed(self):
        pd.testing.assert_frame_equal(simulate_users(100),simulate_users(100))
    def test_funnel(self):
        t=funnel(simulate_users(1000))
        self.assertTrue((t.events<=t.n).all())
        self.assertEqual(len(t),30)
    def test_duplicate(self):
        x=simulate_users(100)
        with self.assertRaises(ValueError): funnel(pd.concat([x,x]))
    def test_invalid_funnel(self):
        x=simulate_users(100); x.loc[0,['clicked','cart','converted']]=[0,0,1]
        with self.assertRaises(ValueError): ab_test(x)
    def test_srm(self):
        x=simulate_users(2000,allocation=.8)
        self.assertTrue(ab_test(x).quality_hold.all())
        self.assertFalse(ab_test(x,allocation=.8).quality_hold.any())
    def test_ab_known(self):
        x=pd.DataFrame({'user_id':range(20),'country':'NL','variant':['A']*10+['B']*10,
                        'clicked':1,'cart':1,'converted':[1]*2+[0]*8+[1]*4+[0]*6})
        t=ab_test(x); self.assertAlmostEqual(t.lift_pp.iloc[0],20)
        self.assertAlmostEqual(standardized_lift(x),20)
        self.assertTrue(t.ci_low_pp.iloc[0]<20<t.ci_high_pp.iloc[0])
    def test_zero_baseline(self):
        x=simulate_users(100); x['converted']=0
        self.assertTrue(ab_test(x).relative_lift.isna().all())
    def test_power(self):
        self.assertGreater(required_n(.1,.01),required_n(.1,.02))
    def test_sdt_perfect(self):
        x=pd.DataFrame(dict(participant_id='p',variant='A',signal=[0,0,1,1],response=[0,0,1,1],score=[0,0,1,1]))
        r=sdt(x).iloc[0]; self.assertTrue(np.isfinite(r.d_prime)); self.assertAlmostEqual(r.criterion,0)
        self.assertEqual(r.auc,1)
    def test_sdt_recovery(self):
        t=sdt(simulate_sdt(120,80)); r=sdt_contrast(t,1000).set_index('metric')
        self.assertGreater(r.loc['d_prime','difference'],.2)
        self.assertLess(r.loc['criterion','difference'],0)
    def test_reserved_country(self):
        x = simulate_users(100)
        x.loc[0, 'country'] = 'ALL'
        with self.assertRaises(ValueError):
            funnel(x)

    def test_sdt_invalid_variant(self):
        x = simulate_sdt()
        x.loc[x.variant.eq('A'), 'variant'] = 'C'
        with self.assertRaises(ValueError):
            sdt(x)

    def test_sdt_missing_class(self):
        x=simulate_sdt(); x=x[x.signal==1]
        with self.assertRaises(ValueError): sdt(x)

if __name__=='__main__': unittest.main()
