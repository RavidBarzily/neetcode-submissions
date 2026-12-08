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
            
            self.best = max(self.best, left + right + curr.val,curr.val , left + curr.val, right + curr.val)

            return max(curr.val, left + curr.val, right + curr.val) 
        
        dfs(root)

        return self.best