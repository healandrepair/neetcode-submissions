"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        node_map = {None: None}
        curr = head

        newHead = curr

        node_list = []
        while curr:
            addNode = Node(curr.val,None,None)
            node_map[curr] = addNode
            curr = curr.next;

        curr = head
        originalHead = head
        
        while curr:
            copiedNode = node_map[curr]
            copiedNode.next = node_map[curr.next]
            copiedNode.random = node_map[curr.random]
            # Update the references
            curr = curr.next
  

        return node_map[originalHead]



        