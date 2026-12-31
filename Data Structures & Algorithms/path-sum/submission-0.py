# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        def getSum(currSum, node):
            if not node:
                return False
            if node and not node.left and not node.right:
                return currSum + node.val == targetSum
            return getSum(currSum + node.val, node.left) or getSum(currSum + node.val, node.right)

        
        return getSum(0,root)