"""Check dispatch order against explicit expectations, including a passing control."""

import unittest
from itertools import permutations

from replay import checkpoint, dispatch_order, restore


class RestartTests(unittest.TestCase):
    def test_mapping_equality_misses_a_reordered_tie(self):
        queue = [("Zebra", 7), ("Amber", 7)]
        recovered = restore(checkpoint(queue, ordered=False))
        self.assertEqual(dict(recovered), dict(queue))
        self.assertEqual(dispatch_order(queue), ["Zebra", "Amber"])
        self.assertEqual(dispatch_order(recovered), ["Amber", "Zebra"])

    def test_alphabetical_arrival_hides_the_bug(self):
        queue = [("Amber", 7), ("Zebra", 7)]
        for ordered in (False, True):
            with self.subTest(ordered=ordered):
                recovered = restore(checkpoint(queue, ordered=ordered))
                self.assertEqual(dispatch_order(recovered), ["Amber", "Zebra"])

    def test_list_preserves_every_three_way_tie(self):
        for names in permutations(["Zebra", "Amber", "Cedar"]):
            with self.subTest(names=names):
                queue = [(name, 7) for name in names]
                recovered = restore(checkpoint(queue, ordered=True))
                self.assertEqual(recovered, queue)
                self.assertEqual(dispatch_order(recovered), list(names))

    def test_due_time_takes_priority_over_arrival_order(self):
        queue = [("Zebra", 7), ("Cedar", 3), ("Amber", 7)]
        recovered = restore(checkpoint(queue, ordered=True))
        self.assertEqual(dispatch_order(recovered), ["Cedar", "Zebra", "Amber"])

    def test_duplicate_ids_are_rejected_before_serialization(self):
        for ordered in (False, True):
            with self.subTest(ordered=ordered):
                with self.assertRaises(ValueError):
                    checkpoint([("Amber", 1), ("Amber", 2)], ordered=ordered)


if __name__ == "__main__":
    unittest.main()
