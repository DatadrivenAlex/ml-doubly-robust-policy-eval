import unittest
from lab import *


class LabTests(unittest.TestCase):
    def test_correction(self):
        self.assertEqual(estimate([Row(1, 1, .5, 1, (.2, .5))]), Evaluation(.5, 1.5, 1))
    def test_no_match(self):
        self.assertEqual(estimate([Row(0, 1, .7, 1, (.5, .25))]), Evaluation(.25, .25, 0))
    def test_exact_model(self):
        self.assertEqual(estimate([Row(0, 0, .4, .75, (.75, .25))]).doubly_robust, .75)
    def test_no_overlap(self):
        with self.assertRaises(ValueError):
            estimate([Row(1, 1, 1., 1, (0, 1))])
