from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:#1 2 3 4 5
        if not head:
            return head
        n = 1
        cur = head
        while cur.next:
            cur = cur.next
            n+=1
        cur.next = head
        k = k%n
        tail = head
        for _ in range(n-k-1):
            tail = tail.next
        head = tail.next
        tail.next = None

        return head


if __name__ =="__main__":
    nums = [1, 2, 3 ,4, 5]
    dummy = ListNode()
    cur = dummy
    for num in nums:
        cur.next = ListNode(num)
        cur = cur.next
    head = dummy.next
    test = Solution()
    res = test.rotateRight(head, 2)
    while res:
        print(res.val)
        res = res.next

