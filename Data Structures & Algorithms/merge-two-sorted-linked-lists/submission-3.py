# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        #make a dummy 
        #tail 

        dummy = ListNode()
        tail = dummy

        # we need to move tail but keep dummt as is 
        while list1 is not None and list2 is not None:

            #if list 1 is smaller
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next

            tail = tail.next
        
        #if one finishes
        if list1 is None:
            tail.next = list2
        else:
            tail.next = list1
        
        return dummy.next
            

        #if list2 is smaller 
        

            
        
            



            

        