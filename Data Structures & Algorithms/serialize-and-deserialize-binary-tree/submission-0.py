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
                return
            res.append(str(curr.val)
                       + ('L' if curr.left else '-')
                       + ('R' if curr.right else '-'))
            dfs(curr.left)
            dfs(curr.right)
        dfs(root)
        return '|'.join(res)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        parts = data.split('|')
        self.idx = 0
        def build():
            entry = parts[self.idx]
            self.idx += 1
            node = TreeNode(int(entry[:-2]))
            if entry[-2] == 'L':
                node.left = build()
            if entry[-1] == 'R':
                node.right = build()
            return node
        return build()
                
        