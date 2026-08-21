from typing import Optional
#需要分别维护小于以及大于等于x的两段链表，尾插法不断更新最后尾首相连

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        small_head = ListNode()
        large_head = ListNode()

        cur = head
        small_cur = small_head
        large_cur = large_head
        while cur:
            if cur.val<x:
                small_cur.next=cur
                small_cur=small_cur.next
            else:
                large_cur.next = cur
                large_cur = large_cur.next
            cur = cur.next
        small_cur.next=large_head.next
        large_cur.next = None
        return small_head.next



