import unittest
from agora.jsonstat import rows
class ReaderTests(unittest.TestCase):
    def test_sparse(self):
        d={"id":["area","year"],"size":[2,2],"dimension":{"area":{"category":{"index":{"b":1,"a":0}}},"year":{"category":{"index":["2023","2024"]}}},"value":{"0":10,"3":20},"status":{"1":"missing"}}
        r=list(rows(d))
        self.assertEqual(r[0]["coordinates"],{"area":"a","year":"2023"})
        self.assertIsNone(r[1]["value"])
        self.assertEqual(r[1]["status"],"missing")
        self.assertEqual(r[3]["value"],20)
    def test_bad_length(self):
        with self.assertRaises(ValueError):
            list(rows({"id":["x"],"size":[1],"dimension":{"x":{"category":{"index":["a"]}}},"value":[]}))
