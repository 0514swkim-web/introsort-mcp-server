"""Introsort engine with comparison/swap counting and optional trace."""
import math


class IntrosortEngine:
    INSERTION_THRESHOLD = 16

    def __init__(self, collect_trace: bool = False):
        self.cmp_count = 0
        self.swp_count = 0
        self.trace = []
        self.collect_trace = collect_trace

    def run(self, array):
        arr = list(array)
        n = len(arr)
        if n <= 1:
            return arr
        max_depth = 2 * int(math.log2(n))
        self._introsort(arr, 0, n - 1, max_depth)
        return arr

    # ---- dispatch -------------------------------------------------------
    def _introsort(self, arr, lo, hi, depth):
        size = hi - lo + 1
        if size <= 1:
            return
        if size <= self.INSERTION_THRESHOLD:
            self._insertion_sort(arr, lo, hi)
        elif depth == 0:
            self._heap_sort(arr, lo, hi)
        else:
            p = self._partition(arr, lo, hi)
            self._introsort(arr, lo, p - 1, depth - 1)
            self._introsort(arr, p + 1, hi, depth - 1)

    def _record(self, algorithm, arr, lo, hi):
        if self.collect_trace:
            self.trace.append({
                "algorithm": algorithm,
                "range": [lo, hi],
                "snapshot": arr[lo:hi + 1],
            })

    # ---- insertion sort -------------------------------------------------
    def _insertion_sort(self, arr, lo, hi):
        self._record("insertion_sort", arr, lo, hi)
        for i in range(lo + 1, hi + 1):
            key = arr[i]
            j = i - 1
            while j >= lo:
                self.cmp_count += 1
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    self.swp_count += 1
                    j -= 1
                else:
                    break
            arr[j + 1] = key

    # ---- heap sort ------------------------------------------------------
    def _heap_sort(self, arr, lo, hi):
        self._record("heap_sort", arr, lo, hi)
        n = hi - lo + 1
        for i in range(n // 2 - 1, -1, -1):
            self._heapify(arr, n, i, lo)
        for i in range(n - 1, 0, -1):
            arr[lo], arr[lo + i] = arr[lo + i], arr[lo]
            self.swp_count += 1
            self._heapify(arr, i, 0, lo)

    def _heapify(self, arr, n, i, off):
        largest, l, r = i, 2 * i + 1, 2 * i + 2
        if l < n:
            self.cmp_count += 1
            if arr[off + l] > arr[off + largest]:
                largest = l
        if r < n:
            self.cmp_count += 1
            if arr[off + r] > arr[off + largest]:
                largest = r
        if largest != i:
            arr[off + i], arr[off + largest] = arr[off + largest], arr[off + i]
            self.swp_count += 1
            self._heapify(arr, n, largest, off)

    # ---- quick sort partition (median-of-three pivot) -------------------
    def _partition(self, arr, lo, hi):
        self._record("quick_sort", arr, lo, hi)
        mid = (lo + hi) // 2
        self._median_of_three(arr, lo, mid, hi)
        pivot = arr[hi]
        i = lo - 1
        for j in range(lo, hi):
            self.cmp_count += 1
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    self.swp_count += 1
        arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
        self.swp_count += 1
        return i + 1

    def _median_of_three(self, arr, lo, mid, hi):
        """Order arr[lo] <= arr[mid] <= arr[hi], then move the median to hi."""
        self.cmp_count += 1
        if arr[lo] > arr[mid]:
            arr[lo], arr[mid] = arr[mid], arr[lo]
            self.swp_count += 1
        self.cmp_count += 1
        if arr[lo] > arr[hi]:
            arr[lo], arr[hi] = arr[hi], arr[lo]
            self.swp_count += 1
        self.cmp_count += 1
        if arr[mid] > arr[hi]:
            arr[mid], arr[hi] = arr[hi], arr[mid]
            self.swp_count += 1
        arr[mid], arr[hi] = arr[hi], arr[mid]
        self.swp_count += 1
