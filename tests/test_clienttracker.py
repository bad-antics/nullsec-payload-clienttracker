import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_clienttracker.core import ClientTracker

class TestTracker(unittest.TestCase):
    def test_track(self):
        t=ClientTracker()
        t.track("AA:BB:CC:DD:EE:FF",-50,"TestAP")
        c=t.get_client("AA:BB:CC:DD:EE:FF")
        self.assertEqual(c["avg_signal"],-50)
    def test_summary(self):
        t=ClientTracker()
        t.track("AA:BB:CC:DD:EE:FF",-50)
        t.track("11:22:33:44:55:66",-70)
        self.assertEqual(t.get_summary()["total_clients"],2)

if __name__=="__main__": unittest.main()
