
class ListNode:#节点类
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyLinkedList:#链表类

    def __init__(self):
        self.dummy_head = ListNode()
        self.size = 0

    def get(self, index: int) -> int:
        if index<0 or index>self.size-1:
            return -1
        Point=self.dummy_head.next
        for i in range(index):
            Point = Point.next
        return Point.val


    def addAtHead(self, val: int) -> None:
        tmp = ListNode(val, None)
        tmp.next=self.dummy_head.next
        self.dummy_head.next = tmp
        self.size += 1

    def addAtTail(self, val: int) -> None:
        Point = self.dummy_head
        for i in range(self.size):
            Point = Point.next
        tail = ListNode(val, None)
        Point.next = tail
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index<0 or index>self.size:
            return
        Point = self.dummy_head
        for i in range(index):
            Point = Point.next
        tmp = ListNode(val, None)
        tmp.next = Point.next
        Point.next = tmp
        self.size += 1
    def deleteAtIndex(self, index: int) -> None:
        if index<0 or index>self.size-1:
            return
        Point = self.dummy_head
        for i in range(index):
            Point = Point.next
        Point.next = Point.next.next
        self.size -= 1


if __name__=="__main__":
    myLinkedList = MyLinkedList()
    myLinkedList.addAtHead(1)
    myLinkedList.addAtTail(3)
    myLinkedList.addAtIndex(1, 2)# 链表变为1->2->3
    myLinkedList.get(1) # 返回2
    myLinkedList.deleteAtIndex(1) # 现在，链表变为1->3
    myLinkedList.get(1) # 返回3