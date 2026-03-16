from typing import Optional
#快慢指针+局部反转

class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None


class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        res = None
        point = slow
        while point:
            nxt = point.next
            point.next = res
            res = point
            point = nxt

        while res and head:
            if res.val!=head:
                return False
            res = res.next
            head = head.next
        return True
