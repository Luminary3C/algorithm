# 双指针法实现反转
#重新定义浪费空间
from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        Point = ListNode(0, head)
        res = ListNode(0, None)
        while Point.next!=None:
            Point = Point.next
            tmp = Point
            tmp.next = res.next
            res.next = Point
        return res.next