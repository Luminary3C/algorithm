# Definition for singly-linked list.
from typing import Optional

#双指针，fast 与 slow。slow 指针每次向后移动一个位置，而 fast 指针向后移动两个位置。

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        fast, slow = head, head
        while fast!= None and fast.next!=None:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                tmp = head
                while(slow!=tmp):
                    slow = slow.next
                    tmp = tmp.next
                return slow
        return None
