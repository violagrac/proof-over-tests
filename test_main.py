import unittest
from main import audit, price, properties, examples


class Mutation(unittest.TestCase):
    def test_bounds(self):
        self.assertIsNone(properties(price))

    def test_baseline(self):
        self.assertEqual(audit(lambda f: examples(f, [[100, 20, 80]]))["score"], .2)

    def test_mutants(self):
        self.assertEqual(audit(properties)["survived"], [])

    def test_bad_oracle(self):
        with self.assertRaises(ValueError):
            audit(lambda f: examples(f, [[1, 100, 1]]))

    def test_empty(self):
        self.assertEqual(audit(lambda f: examples(f, []))["score"], 0)
