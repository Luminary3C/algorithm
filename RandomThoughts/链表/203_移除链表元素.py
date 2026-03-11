# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import Optional

from inOutDemo import ListNode


# 定义单向链表节点
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 链表操作辅助类
class LinkedListHelper:
    # 辅助函数：将列表转换为链表
    @staticmethod
    def list_to_linkedlist(data: list) -> Optional[ListNode]:
        if not data:
            return None

        # 创建一个虚拟头结点，方便操作
        dummy = ListNode()
        current = dummy
        for val in data:
            current.next = ListNode(val)
            current = current.next
        return dummy.next

    # 辅助函数：打印链表
    @staticmethod
    def print_linkedlist(head: Optional[ListNode]):
        values = []
        current = head
        while current:
            values.append(str(current.val))
            current = current.next
        print(" -> ".join(values))
        print(f"List representation: [{', '.join(values)}]")


class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        fake_head = ListNode(val = 0, next = head)
        point = fake_head
        while point.next!=None:
            next_point = point.next
            if next_point.val == val:
                point.next = next_point.next
            else:
                point = point.next
        return fake_head.next


if __name__=="__main__":
    head_list = [1, 2, 6, 3, 4, 5, 6]
    val_to_remove = 6

    # 1. 准备数据：将列表转换为链表
    original_head = LinkedListHelper.list_to_linkedlist(head_list)
    print("📚 原始链表:")
    LinkedListHelper.print_linkedlist(original_head)
    print("\n" + "-" * 30 + "\n")

    # 2. 执行操作：删除值为 6 的节点
    solver = Solution()
    modified_head = solver.removeElements(original_head, val_to_remove)

    # 3. 打印结果：显示修改后的链表
    print("✅ 修改后的链表 (删除所有值为 6 的节点):")
    LinkedListHelper.print_linkedlist(modified_head)