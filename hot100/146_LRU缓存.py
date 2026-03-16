#双向链表，hashmap存储key:node，方便查找链表中是否存在该节点
class ListNode:
    def __init__(self, key = None, value = None):
        self.key = key
        self.val = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashmap = {}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def move_to_tail(self, key):#将关键字为key的节点移到队尾
        node = self.hashmap[key]
        node.prev.next = node.next
        node.next.prev = node.prev

        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key:int)->int:
        if key not in self.hashmap:
            return -1
        self.move_to_tail(key)
        node = self.hashmap[key]
        return node.val

    def put(self, key:int, value:int)->None:
        if key in self.hashmap:
            self.hashmap[key].val = value
            self.move_to_tail(key)

        else:
            if len(self.hashmap)==self.capacity:
                self.hashmap.pop(self.head.next.key)
                self.head.next = self.head.next.next
                self.head.next.prev = self.head
            node = ListNode(key, value)
            self.hashmap[key] = node
            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node


