# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        size = 0
        oldHead = head
        curr = head
        while curr:
            size += 1
            curr = curr.next

        if (size == 1):
            return None

        nodeToRemove = size - n
        if (n == size):
            return head.next

        print(nodeToRemove)
        newCurr = oldHead
        
        newCount = 0
        prev = None
        while newCurr:
            prev = newCurr
            newCount += 1
            if (newCount == nodeToRemove):
                newCurr.next = newCurr.next.next
                break;
            newCurr = newCurr.next

        return oldHead
            






