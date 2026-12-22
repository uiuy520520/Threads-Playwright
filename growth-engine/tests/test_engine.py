import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from engine import score,metrics,CONFIG
class Test(unittest.TestCase):
 def test_score(self): self.assertEqual(score(dict(ad_status='organic',**{k:80 for k in CONFIG['weights']}))['score'],80)
 def test_ad(self): self.assertEqual(score({'ad_status':'paid_ad'})['status'],'excluded')
 def test_unknown(self): self.assertEqual(score({'ad_status':'unknown'})['status'],'review')
 def test_missing(self): self.assertIsNone(score({'ad_status':'organic'})['score'])
 def test_metrics(self): self.assertEqual(metrics(dict(views=100,likes=5,replies=2,reposts=1,quotes=0))['engagement_rate_pct'],8)
 def test_zero(self): self.assertIsNone(metrics({'views':0})['engagement_rate_pct'])
 def test_missing_metric(self): self.assertIsNone(metrics({'views':100,'likes':5})['engagement_rate_pct'])
if __name__=='__main__': unittest.main()
