class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r, res = 0, len(heights)-1, 0

        while l != r:
            current = (r-l) * min(heights[l],heights[r])
            print(current)
            res = max(current,res)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return res