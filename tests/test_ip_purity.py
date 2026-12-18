import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import ip_purity as ip

def info(asn=64500, hosting=False, proxy=False, mobile=False):
    return {"ip": "203.0.113.7", "sb": {"asn": asn},
            "api": {"hosting": hosting, "proxy": proxy, "mobile": mobile}}

class TestScore(unittest.TestCase):
    def test_residential_clean(self):
        self.assertEqual(ip.score(info())[0], 100)
    def test_datacenter_asn(self):
        self.assertEqual(ip.score(info(asn=16509))[0], 55)
    def test_all_signals_floor_zero(self):
        self.assertEqual(ip.score(info(asn=16509, hosting=True, proxy=True))[0], 0)
    def test_mobile_no_deduction(self):
        points, notes = ip.score(info(mobile=True))
        self.assertEqual(points, 100)
        self.assertTrue(any("mobile" in n for n in notes))
    def test_demo_and_explain(self):
        self.assertEqual(ip.main.__defaults__, None)  # main takes no args; smoke via score
        self.assertEqual(ip.score(ip.DEMO_INFO)[0], 100)

if __name__ == "__main__":
    unittest.main()
