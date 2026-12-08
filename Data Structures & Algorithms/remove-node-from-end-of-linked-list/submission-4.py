# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # reverse it 
        # count it and adjust
        # reverseback
        current = head
        count = 0

        while current is not None:
            count +=1
            current = current.next

        # print(count)
        remove_index = count - n
        print(remove_index)
        print('................')

        if remove_index == 0:
            return head.next

        # remove index starting from 0
        index = 0
        current = head
        # print(current1.val)

        for x in range(remove_index-1):
            current = current.next
        
        current.next = current.next.next
        return head

        # while current1 is not None:
        #     index +=1
        #     # print(index)
        
        #     if index ==remove_index:
        #          # print('inside')
        #          current1.next = current1.next.next
            
        #     current1 = current1.next
        
        # return head
        

        