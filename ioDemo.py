from collections import defaultdict, deque
from typing import List, Optional

#defaultdict可以向字典中添加不存在的键
#要记录递归的变量，有两种方法，一种是nonlocal，一种是利用类中的成员变量

#input函数返回字符串类型的数据
dic = set()#集合类型
def main():
    data1 = list(map(int, input("输入以逗号分割的一行数据：").split(",")))
    for i,item in enumerate(data1):
        print(i,item)
    #三维列表初始化
    i, j, k = 0, 0, 0
    dp = [[[0 for _ in range(i)] for _ in range(j)] for _ in range(k)]

#子数组要求是原数组中的连续元素，子序列不要求

#最大的哨兵
float("inf")
#链表定义
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next
#按照list构建单链表
def create_linked_list(arr):
    dummy = ListNode(0)
    curr = dummy
    for x in arr:
        curr.next = ListNode(x)
        curr = curr.next
    return dummy.next

#二叉树的定义
class TreeNode:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

#层序遍历构建二叉树
def build_tree(data: List[Optional[int]]) -> Optional[TreeNode]:
    """将层序遍历列表转换为 TreeNode 结构"""
    if not data:
        return None

    root = TreeNode(data[0])
    queue = deque([root])
    i = 1
    while queue and i < len(data):
        node = queue.popleft()

        # 处理左子节点
        if i < len(data) and data[i] is not None:
            node.left = TreeNode(data[i])
            queue.append(node.left)
        i += 1

        # 处理右子节点
        if i < len(data) and data[i] is not None:
            node.right = TreeNode(data[i])
            queue.append(node.right)
        i += 1
    return root
#层序遍历二叉树
def levelOrder(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    res = []
    p = deque([root])
    while p:
        size = len(p)
        levelres = []
        for _ in range(size):
            node = p.popleft()
            levelres.append(node.val)
            if node.left:
                p.append(node.left)
            if node.right:
                p.append(node.right)
        res.append(levelres)
    return res

if __name__ == "__main__":
    main()