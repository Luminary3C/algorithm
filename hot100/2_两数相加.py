from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num = 0
        point = res = ListNode()
        while l1 or l2 or num:# 有一个不是空节点，或者还有进位，就继续迭代
            if l1:
                num+=l1.val
                l1=l1.next
            if l2:
                num+=l2.val
                l2=l2.next
            point.next=ListNode(num%10)
            num=num//10
            point = point.next
        return res.next

