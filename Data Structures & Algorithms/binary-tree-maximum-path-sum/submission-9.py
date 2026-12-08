# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float('-INF')

        def dfs(curr):
            if not curr:
                return 0
            
            left = dfs(curr.left) 
            right = dfs(curr.right)
            left = max(left, 0)
            right = max(right, 0)
            self.best = max(self.best, left + right + curr.val)

            return max(left, right) + curr.val
        
        dfs(root)

        return self.best