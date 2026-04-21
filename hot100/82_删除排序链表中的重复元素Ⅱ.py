from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        dummy = ListNode(0, head)
        pre = dummy
        cur = head

        while cur and cur.next:
            if cur.val == cur.next.val:
                # 发现重复，找到重复区间的最后一个节点
                val = cur.val
                while cur and cur.val == val:
                    cur = cur.next
                # 跳过所有重复节点，直接连接
                pre.next = cur
            else:
                # 没有重复，pre 和 cur 同时前移
                pre = cur
                cur = cur.next

        return dummy.next