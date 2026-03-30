from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        cur = head
        pre = dummy
        while cur and cur.next:
            nxt = cur.next
            cur.next = nxt.next
            pre.next = nxt
            nxt.next = cur
            pre = cur
            cur = cur.next
        return dummy.next


