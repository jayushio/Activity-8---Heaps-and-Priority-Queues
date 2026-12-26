class MinHeap:
    """Array-based heap. Children of index i are 2i+1 and 2i+2."""

    def __init__(self):
        self.data = []

    def _before(self, a, b):
        return a < b

    def size(self):
        return len(self.data)

    def peek(self):
        return self.data[0] if self.data else None

    def insert(self, value):
        d = self.data
        d.append(value)
        i = len(d) - 1
        while i > 0:
            parent = (i - 1) // 2
            if not self._before(d[i], d[parent]):
                break
            d[i], d[parent] = d[parent], d[i]
            i = parent

    def extract(self):
        d = self.data
        if not d:
            return None
        top = d[0]
        last = d.pop()
        if d:
            d[0] = last
            self._sift_down(0)
        return top

    def _sift_down(self, i):
        d = self.data
        n = len(d)
        while True:
            best = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and self._before(d[child], d[best]):
                    best = child
            if best == i:
                return
            d[i], d[best] = d[best], d[i]
            i = best


class MaxHeap(MinHeap):
    def _before(self, a, b):
        return a > b


def heap_sort(items):
    """Return a new list in ascending order."""
    heap = MaxHeap()
    for x in items:
        heap.insert(x)
    result = [heap.extract() for _ in range(heap.size())]
    result.reverse()
    return result


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        return None
    heap = MinHeap()
    for x in numbers:
        if heap.size() < k:
            heap.insert(x)
        elif x > heap.peek():
            heap.extract()
            heap.insert(x)
    return heap.peek()


def merge_sorted(arrays):
    heap = MinHeap()
    position = [0] * len(arrays)
    for source, array in enumerate(arrays):
        if array:
            heap.insert((array[0], source))
    result = []
    while heap.size():
        value, source = heap.extract()
        result.append(value)
        position[source] += 1
        if position[source] < len(arrays[source]):
            heap.insert((arrays[source][position[source]], source))
    return result


def schedule(jobs):
    """jobs: list of (name, priority). Higher priority runs first; ties keep arrival order."""
    heap = MaxHeap()
    for order, (name, priority) in enumerate(jobs):
        heap.insert((priority, -order, name))
    released = []
    while heap.size():
        released.append(heap.extract()[2])
    return released


def main():
    numbers = [5, 9, 11, 14, 19, 17, 18, 13]

    for title, heap in (("1. Min-heap", MinHeap()), ("2. Max-heap", MaxHeap())):
        for x in numbers:
            heap.insert(x)
        print(title, [heap.extract() for _ in range(heap.size())])

    print("3. Heap sort", heap_sort([4, 10, 3, 5, 1]))
    print("4. 3rd largest", kth_largest(numbers, 3))
    print("5. Merge", merge_sorted([[1, 4, 9, 12], [2, 3], [0, 5, 6, 7, 20]]))
    jobs = [("backup", 2), ("alert", 5), ("email", 1), ("update", 3)]
    print("6. Release order", schedule(jobs))


if __name__ == "__main__":
    main()
