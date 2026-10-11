from typing import Optional
# 尾节点处接入另一个链表的开头
# 这样就确保两链表的长度相同，当p == q时，要么是相交节点，要么是空节点。

class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        beginA, beginB = headA, headB
        while beginA!=beginB:
            if beginA:
                beginA = beginA.next
            else:
                beginA = headB
            if beginB:
                beginB = beginB.next
            else:
                beginB = headA

        return beginA

