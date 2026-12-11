# Created and owned by Shoukhin.
import unittest
from tool import audit
def routes(*cidrs):
    return [{"name":str(i),"cidr":c} for i,c in enumerate(cidrs)]
class Tests(unittest.TestCase):
    def test_disjoint(self):
        self.assertEqual(audit(routes("192.0.2.0/25","192.0.2.128/25"))["conflicts"],[])
    def test_containment(self):
        self.assertEqual(audit(routes("192.0.2.0/24","192.0.2.64/26"))["conflicts"][0]["relation"],"first_contains_second")
        self.assertEqual(audit(routes("192.0.2.64/26","192.0.2.0/24"))["conflicts"][0]["relation"],"second_contains_first")
    def test_duplicate(self):
        self.assertEqual(audit(routes("2001:db8::/32","2001:db8::/32"))["conflicts"][0]["relation"],"duplicate")
    def test_mixed(self):
        self.assertEqual(audit(routes("0.0.0.0/0","::/0"))["conflicts"],[])
    def test_ipv6(self):
        self.assertEqual(len(audit(routes("2001:db8::/32","2001:db8:1::/48"))["conflicts"]),1)
    def test_invalid(self):
        for data in ({},[None],routes("192.0.2.1/24"),routes("192.0.2.1"),[{"name":"a","cidr":"192.0.2.0/24"}]*2):
            with self.assertRaises(ValueError): audit(data)
