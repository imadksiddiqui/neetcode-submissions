class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums))] 
        count = defaultdict(list)

        for n in nums:
            count[n] = count.get(n,0) + 1
        for key, value in count.items():
            freq[value-1].append(key)

        res = []
        for f in range(len(freq)-1,-1,-1):
            res.extend(freq[f])
            if len(res) == k:
                return res
