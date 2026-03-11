from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        pre = dummy
        cur = dummy.next
        while cur != None and cur.next != None:
            pos = cur.next
            cur.next = pos.next
            pos.next = cur
            pre.next = pos
            pre = cur
            cur = cur.next

        return dummy.next

    def print_list(self, head: Optional[ListNode]):
        current = head
        nodes = []
        while current:
            nodes.append(str(current.val))
            current = current.next
        print("当前链表状态: " + " -> ".join(nodes))


if __name__ == '__main__':
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    solver = Solution()
    solver.print_list(head)
    result_head = solver.swapPairs(head)
    print("\n=== 最终结果 ===")
    solver.print_list(result_head)