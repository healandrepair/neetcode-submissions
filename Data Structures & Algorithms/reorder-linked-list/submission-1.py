# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        mid_node = self.middle_list(head)
        secondHalf = mid_node.next
        mid_node.next = None
        reversed_head = self.reverse_list(secondHalf)

        start_node = head

        while start_node and reversed_head:
            tempNext1 = start_node.next
            tempNext2 = reversed_head.next
            start_node.next = reversed_head
            reversed_head.next = tempNext1
            start_node = tempNext1
            reversed_head = tempNext2


        



    
    def middle_list(self, head):
        slow, fast = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next;

        return slow;
    
    def reverse_list(self, head):

        prev = None;
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        return prev


            

