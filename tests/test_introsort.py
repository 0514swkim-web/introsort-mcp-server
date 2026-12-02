import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from introsort import IntrosortEngine  # noqa: E402

# Team-wide test cases (n = 20) and the counts reported in the presentation.
CASES = {
    "random": ([45, 12, 89, 5, 67, 23, 91, 34, 72, 18, 56, 3, 80, 29, 61, 41, 14, 77, 50, 22], 95, 69),
    "nearly_sorted": ([1, 2, 4, 3, 5, 6, 8, 7, 9, 10, 12, 11, 13, 14, 16, 15, 17, 18, 20, 19], 43, 7),
    "reverse_sorted": (list(range(20, 0, -1)), 91, 72),
    "many_duplicates": ([5, 5, 1, 9, 5, 1, 9, 5, 5, 9, 1, 5, 9, 1, 5, 5, 1, 9, 5, 1], 58, 34),
}


class TestIntrosort(unittest.TestCase):
    def test_team_cases_sorted_and_counts(self):
        for name, (arr, cmp_expected, swp_expected) in CASES.items():
            with self.subTest(name):
                engine = IntrosortEngine()
                self.assertEqual(engine.run(arr), sorted(arr))
                self.assertEqual(engine.cmp_count, cmp_expected)
                self.assertEqual(engine.swp_count, swp_expected)

    def test_does_not_mutate_input(self):
        arr = [3, 1, 2]
        IntrosortEngine().run(arr)
        self.assertEqual(arr, [3, 1, 2])

    def test_edge_cases(self):
        for arr in ([], [1], [2, 1], [7] * 50):
            self.assertEqual(IntrosortEngine().run(arr), sorted(arr))

    def test_random_arrays(self):
        rng = random.Random(0)
        for _ in range(300):
            arr = [rng.randint(-100, 100) for _ in range(rng.randint(0, 500))]
            self.assertEqual(IntrosortEngine().run(arr), sorted(arr))

    def test_heap_sort_fallback(self):
        # depth = 0 forces the Heap Sort path on a large range
        arr = list(range(100, 0, -1))
        engine = IntrosortEngine(collect_trace=True)
        engine._introsort(arr, 0, len(arr) - 1, 0)
        self.assertEqual(arr, sorted(arr))
        self.assertEqual(engine.trace[0]["algorithm"], "heap_sort")

    def test_trace_records_algorithms(self):
        engine = IntrosortEngine(collect_trace=True)
        engine.run(CASES["random"][0])
        algos = {step["algorithm"] for step in engine.trace}
        self.assertEqual(algos, {"quick_sort", "insertion_sort"})


if __name__ == "__main__":
    unittest.main()
