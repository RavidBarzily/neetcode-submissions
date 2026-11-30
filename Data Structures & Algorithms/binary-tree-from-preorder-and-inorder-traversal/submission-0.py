# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v: i for i, v in enumerate(inorder)} 

        def dfs(start, l, r):
            if l > r:
                return None
            node = TreeNode(preorder[start])
            mid = idx[preorder[start]]
            node.left = dfs(start + 1, l, mid - 1)
            node.right = dfs(start + 1 + mid - l, mid + 1, r)
            return node
            

        return dfs(0, 0, len(inorder) - 1)