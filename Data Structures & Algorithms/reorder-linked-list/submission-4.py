# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #split the thing in half
        #reverse the array
        #alternate

        #find the middle using fast and slow 
        slow = head
        fast = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        

        second = slow.next
        slow.next =None
        prev= None

        current = second

        # now u hv the head of the second as the head od the second portion

        while current is not None:
            next_node = current.next 
            current.next = prev
            prev = current
            current = next_node

        
        # alternate 
        first = head
        second = prev

        while second is not None:
            #mark the next 2 nodes
            first_next = first.next
            second_next = second.next

            #link 
            first.next = second
            second.next = first_next

            #increment
            first = first_next
            second = second_next



        