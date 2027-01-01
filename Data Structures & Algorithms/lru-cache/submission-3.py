class Node:
    def __init__(self, value, key):
        self.value = value
        self.key = key

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity

        self.left = Node(0,0)
        self.right = Node(0,0)

        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        if (key in self.cache):
            valueNode = self.cache[key]
            self.remove(valueNode)
            self.insert(valueNode)
            return valueNode.value
        
        return -1

    def put(self, key: int, value: int) -> None:
        if (key in self.cache):
            valueNode = self.cache[key]
            self.remove(valueNode)
            newNode = Node(value, key)
            self.cache[key] = newNode
            self.insert(newNode)
        else:
            if (len(self.cache) >= self.capacity):
                oldestNode = self.left.next
                del self.cache[oldestNode.key]
                self.remove(oldestNode)
    
            newNode = Node(value, key)
            self.cache[key] = newNode
            self.insert(newNode)

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev 

    def insert(self, node):
        # Stitch the dummy tail's previous node to the new node
        latestNode = self.right.prev
        latestNode.next = node

        # Set the nodes prev and next
        node.prev = latestNode
        node.next = self.right

        # set the dummy tail's prev to the node
        self.right.prev = node

