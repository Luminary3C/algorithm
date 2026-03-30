from typing import Optional
#统计链表的长度，不足k则不反转
#反转的上一个节点记为p0，每次循环要更新
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n = 0
        point = head
        while point:
            n+=1
            point = point.next
        dummy = ListNode(0, head)
        p0 = dummy
        pre = None
        cur = head
        while n>=k:
            n-=k
            for _ in range(k):
                nxt = cur.next
                cur.next = pre
                pre = cur
                cur = nxt
            tmp = p0.next
            p0.next.next = cur
            p0.next = pre
            p0 = tmp
        return dummy.next




