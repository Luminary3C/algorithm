from typing import Optional
#双指针，让fast移动n步，然后让fast和slow同时移动，直到fast指向链表末尾。删掉slow所指向的节点就可以了。
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None

        new_head = self.swapListNode(head)
        dummy = ListNode(0, new_head)
        pre = dummy
        for _ in range(n - 1):
            pre = pre.next

        if pre.next:
            pre.next = pre.next.next
        head_after_deletion = dummy.next
        final_head = self.swapListNode(head_after_deletion)
        return final_head

    def swapListNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        pre = None
        cur = head
        while cur:
            pos = cur.next
            cur.next = pre
            pre = cur
            cur = pos
        return pre

