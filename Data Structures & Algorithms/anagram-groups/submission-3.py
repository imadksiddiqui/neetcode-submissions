class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        hashmap = defaultdict(list) 

        for s in strs:
            count = Counter(s)
            hashmap[frozenset(count.items())].append(s)

        return list(hashmap.values())