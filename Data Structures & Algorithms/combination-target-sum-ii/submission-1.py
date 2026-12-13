class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = set()

        def backtrack(i, cur, summ):
            if summ == target:
                res.add(tuple(cur))

            if summ > target or i > len(candidates)-1:
                return

            cur.append(candidates[i])
            backtrack(i+1,cur,summ+candidates[i])

            cur.pop()
            backtrack(i+1,cur,summ)            


        candidates.sort()
        backtrack(0,[],0)
        return [list(s) for s in res]