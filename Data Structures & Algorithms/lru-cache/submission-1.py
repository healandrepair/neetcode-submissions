class Node:
    def __init__(self, value):
        self.value = value

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.order = []
        self.capacity = capacity

    def get(self, key: int) -> int:
        if (key in self.cache):
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key].value
        
        return -1

    def put(self, key: int, value: int) -> None:
        if (key in self.cache):
            self.order.remove(key) # Remove operation is expensive
            self.cache[key] = Node(value)
            self.order.append(key)
        else:
            if (len(self.order) >= self.capacity):
                oldestKey = self.order.pop(0)
                del self.cache[oldestKey]
    
            self.cache[key] = Node(value)
            self.order.append(key)