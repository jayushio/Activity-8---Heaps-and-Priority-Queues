import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import MinHeap, MaxHeap, heap_sort, kth_largest, merge_sorted, schedule

# empty, single, duplicates, long random
CASES = [[], [7], [3, 1, 3, 2, 1], [random.randint(-500, 500) for _ in range(1000)]]


def drain(heap, items):
    for x in items:
        heap.insert(x)
    assert heap.size() == len(items)
    return [heap.extract() for _ in range(len(items))]


class TestHeaps(unittest.TestCase):
    def test_min_and_max_heap(self):
        for case in CASES:
            self.assertEqual(drain(MinHeap(), case), sorted(case))
            self.assertEqual(drain(MaxHeap(), case), sorted(case, reverse=True))

    def test_empty_and_peek(self):
        heap = MinHeap()
        self.assertIsNone(heap.peek())
        self.assertIsNone(heap.extract())
        heap.insert(4)
        self.assertEqual((heap.peek(), heap.size()), (4, 1))

    def test_heap_sort(self):
        extra = [[4, 10, 3, 5, 1], [1, 2, 3, 4], [4, 3, 2, 1]]
        for case in CASES + extra:
            self.assertEqual(heap_sort(case), sorted(case))

    def test_kth_largest(self):
        self.assertIsNone(kth_largest([], 1))
        for case in CASES[1:]:
            expected = sorted(case, reverse=True)
            for k in range(1, len(case) + 1, max(1, len(case) // 20)):
                self.assertEqual(kth_largest(case, k), expected[k - 1])

    def test_merge(self):
        for case in CASES:
            arrays = [sorted(case[:1]), sorted(case[1:4]), sorted(case[4:])]
            self.assertEqual(merge_sorted(arrays), sorted(case))

    def test_scheduler(self):
        self.assertEqual(schedule([]), [])
        self.assertEqual(schedule([("a", 1)]), ["a"])
        self.assertEqual(schedule([("a", 1), ("b", 2), ("c", 2)]), ["b", "c", "a"])
        jobs = [(i, random.randint(1, 10)) for i in range(200)]
        expected = [n for n, p in sorted(jobs, key=lambda j: -j[1])]
        self.assertEqual(schedule(jobs), expected)


if __name__ == "__main__":
    unittest.main()
