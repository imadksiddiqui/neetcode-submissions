class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            count = Counter(s)
            res[frozenset(count.items())].append(s)

        return [i for i in res.values()]

        