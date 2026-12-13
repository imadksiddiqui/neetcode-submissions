class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
            
        def backtrack(i):
            if i == len(nums)-1:
                return [[nums[i]]]

            old = backtrack(i+1)
            new = []

            for x in old:
                for y in range(len(x)+1):
                    x.insert(y,nums[i])
                    new.append(x.copy())
                    #print(new)
                    x.pop(y)

            return new

        
        return backtrack(0)