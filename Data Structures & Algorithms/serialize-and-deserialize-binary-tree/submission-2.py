# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:      
        res = []
        def dfs(curr):
            if not curr:
                return None

            s = str(curr.val) + ("L" if curr.left else "-") + ("R" if curr.right else "-")
            res.append(s)

            dfs(curr.left)
            dfs(curr.right)

        dfs(root)
        return "|".join(res)

            

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        entry = data.split("|")
        dummy = TreeNode()
        curr = dummy
        def dfs(curr, i):
            if i >= len(entry) or i == -1:
                return None, -1

            curr.val = int(entry[i][:-2])
            idx = i
            if entry[idx][-2] == 'L':
                curr.left, i = dfs(TreeNode(), i + 1)

            if entry[idx][-1] == 'R':
                curr.right, i = dfs(TreeNode(), i + 1)

            return curr, i

        dfs(curr, 0)
        return dummy
