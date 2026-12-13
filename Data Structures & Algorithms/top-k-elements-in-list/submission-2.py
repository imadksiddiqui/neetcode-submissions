class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        res = []

        for n in nums:
            count[n] += 1
        
        heap = []
        for key, value in count.items():
            heapq.heappush(heap, (value,key))
            if len(heap) > k:
                heapq.heappop(heap)

        print(heap)
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res