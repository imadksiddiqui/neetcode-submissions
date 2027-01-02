class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        count = Counter(words)
        heap = []
        res = []

        for key, value in count.items():
            heapq.heappush(heap, (-value,key))

        while k != 0:
            res.append(heapq.heappop(heap)[1])
            k -= 1

        return res