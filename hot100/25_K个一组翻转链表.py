from typing import Optional
#统计链表的长度，不足k则不反转
#需要额外记录上一组翻转后的尾部节点，以及本次翻转的尾节点
#每次翻转之后更新尾部系欸但
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n = 0
        cur = head
        while cur:
            n += 1
            cur = cur.next

        dummy = ListNode(0, head)
        prev_group_tail = dummy
        pre = None
        cur = head

        while n >= k:
            n -= k

            for _ in range(k):
                nxt = cur.next
                cur.next = pre
                pre = cur
                cur = nxt

            new_group_tail = prev_group_tail.next
            new_group_tail.next = cur
            prev_group_tail.next = pre
            prev_group_tail = new_group_tail

        return dummy.next




