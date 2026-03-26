from typing import Optional
#判圈算法，相遇点移动a步到入环口，a为从头节点到入环口的位置

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow, fast = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if fast==slow:
                while head!=slow:
                    head = head.next
                    slow = slow.next
                return slow
        return None


