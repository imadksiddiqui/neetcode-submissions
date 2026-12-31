class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {} # key : node in double ll

        self.first, self.last = Node(0, 0), Node(0, 0)
        self.first.next, self.last.prev = self.last, self.first
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        node.prev.next, node.next.prev = node.next, node.prev
        #self.first.next, node.prev, node.next = node, self.first, self.first.next
        node.prev, node.next, self.first.next.prev, self.first.next = self.first, self.first.next, node, node
        #old_first = self.first.next
        #self.first.next, node.prev, node.next, old_first.prev = node, self.first, old_first, node
        return node.val
        

    def put(self, key: int, value: int) -> None:
        node = None
        if key not in self.cache:
            self.cache[key] = Node(key,value)
            node = self.cache[key]
        else:
            self.cache[key].val = value
            node = self.cache[key]
            node.prev.next, node.next.prev = node.next, node.prev

        #self.first.next, node.prev, node.next = node, self.first, self.first.next
        node.prev, node.next, self.first.next.prev, self.first.next = self.first, self.first.next, node, node
        # old_first = self.first.next
        # self.first.next, node.prev, node.next, old_first.prev = node, self.first, old_first, node

        if len(self.cache) > self.size:
            node = self.last.prev
            del self.cache[node.key]
            self.last.prev.prev.next, self.last.prev = self.last, self.last.prev.prev


        

