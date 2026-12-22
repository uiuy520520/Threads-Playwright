import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from windsor_adapter import run
class TestWindsor(unittest.TestCase):
 def row(self): return dict(account_name='demo',post_id='1',post_timestamp='2026-12-20T00:00:00Z',data_fetched_at='2026-12-22T00:00:00',post_media_type='IMAGE',post_views=100,post_likes=2,post_replies=1,post_reposts=0,post_quotes=0)
 def test_success(self): self.assertEqual(run({'status':'done','data':[self.row()]})['groups'][0]['engagement_rate_pct'],3)
 def test_duplicate(self): self.assertEqual(run({'status':'done','data':[self.row(),self.row()]})['posts'],1)
 def test_conflict(self): self.assertEqual(run({'status':'done','data':[self.row(),dict(self.row(),post_views=9)]})['status'],'blocked')
 def test_pending(self): self.assertEqual(run({'status':'pending'})['status'],'blocked')
 def test_missing(self): self.assertEqual(run({'status':'done','data':[dict(self.row(),post_views=None)]})['status'],'partial')
 def test_zero(self): self.assertIsNone(run({'status':'done','data':[dict(self.row(),post_views=0)]})['groups'][0]['engagement_rate_pct'])
