# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:


        dummy = ListNode()
        tail = dummy 
        visited = []
        index = 0

        #use a set for visitited more efficiet.  visitied = set ()
        #visited.add()
        while head is not None:
            
            if head.next in visited:
                return True
            else:
                visited.append(head)
            
            head = head.next
        
        return False
            
        