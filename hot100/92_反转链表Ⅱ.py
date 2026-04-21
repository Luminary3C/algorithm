from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_list(nums):
    if nums is None:
        return
    dummy = ListNode()
    point = dummy
    for num in nums:
        node = ListNode(num)
        point.next = node
        point = point.next

    return dummy

def reverseBetween(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    p0 = dummy
    for _ in range(left-1):
        p0 = p0.next
    pre = None
    cur = p0.next
    for _ in range(right-left+1):
        nxt = cur.next
        cur.next = pre
        pre = cur
        cur = nxt
    p0.next.next = cur
    p0.next = pre


nums = list(map(int, input().split(" ")))
left = int(input())
right = int(input())
head = create_list(nums)
res = reverseBetween(head, left, right)
print(res)

