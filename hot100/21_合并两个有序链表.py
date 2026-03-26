from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        l1, l2 = list1, list2
        res = ListNode()
        cur = res
        while l1 and l2:
            if l1.val<l2.val:
                cur.next = l1
                cur = cur.next
                l1=l1.next
            else:
                cur.next = l2
                cur = cur.next
                l2 = l2.next
        if l1:
            cur.next=l1
        elif l2:
            cur.next=l2
        return res.next


