from typing import Optional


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

