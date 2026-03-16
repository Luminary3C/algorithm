from typing import Optional

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


def create_linked_list_with_cycle(arr, pos):
    if not arr: return None

    dummy = ListNode(0)
    curr = dummy
    cycle_node = None

    for i, val in enumerate(arr):
        curr.next = ListNode(val)
        curr = curr.next
        # 如果当前索引正好是 pos，我们就把它存起来
        if i == pos:
            cycle_node = curr

    # 遍历结束时，curr 停在尾部。如果有环，直接连到刚才存的节点上
    if cycle_node:
        curr.next = cycle_node

    return dummy.next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow==fast:
                return True
        return False


if __name__=="__main__":
    nums = map(int, input().split(" "))
    pos = int(input())
    head = create_linked_list_with_cycle(nums, pos)
    test = Solution()
    res = test.hasCycle(head)
    print(res)


