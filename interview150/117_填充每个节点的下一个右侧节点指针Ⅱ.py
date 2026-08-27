from collections import deque
#层序遍历。将每一层的节点按照顺序链接起来
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return None
        q = deque([root])
        while q:
            size = len(q)#当前层的层序长度
            for i in range(size):

                node = q.popleft()
                if i < size-1:
                    node.next = q[0]
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

        return root



