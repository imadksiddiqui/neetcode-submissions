class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []

        def backtrack(i, cur, summ):
            if i == len(nums) or summ > target:
                return
            if summ == target:
                res.append(cur.copy())
                return

            cur.append(nums[i])
            #backtrack(i+1,cur, summ+nums[i])
            backtrack(i,cur,summ+nums[i])

            cur.pop()
            backtrack(i+1,cur,summ)


        backtrack(0,[], 0)
        return res