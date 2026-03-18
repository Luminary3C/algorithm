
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

def reverse(head, left, right):
    pre_node = head
    count = 1
    while count<left:
        pre_node = pre_node.next
        count+=1
    cur_node = pre_node.next
    while count!=right:
        count+=1
        next_node = cur_node.next
        cur_node.next = next_node.next
        next_node.next = pre_node.next
        pre_node.next = next_node
    #return head.next
    res = []
    point = head.next
    while point is not None:
        res.append(point.val)
        point = point.next
    return res




nums = list(map(int, input().split(" ")))
left = int(input())
right = int(input())
head = create_list(nums)
res = reverse(head, left, right)
print(res)

