# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        def dfs(root):
            if not root:
                return ""
           
            curr = str(root.val)
            curr += ('L' if root.left else '-')
            curr += ('R' if root.right else '-')

            left = dfs(root.left)
            right = dfs(root.right)
            if left:
                curr += '|' + left
            if right: 
                curr += '|' + right

            return curr
        
        return dfs(root)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        nodes = data.split('|')
        self.idx = 0

        def build():
            if self.idx == len(nodes):
                return None
            entry = nodes[self.idx]
            self.idx += 1
            curr = TreeNode(int(entry[:-2]))
            if entry[-2] == 'L':
                curr.left = build()
            if entry[-1] == 'R':
                curr.right = build()
            return curr
        
        return build()
            
            


