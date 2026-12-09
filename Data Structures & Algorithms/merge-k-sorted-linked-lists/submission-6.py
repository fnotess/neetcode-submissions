# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if not lists:
            return None

        while len(lists)>1:
            #then 
            merged_lists = []

            for i in range(0,len(lists),2):
                #take i and i+1
                if i+1 < len(lists):
                  merged = self.mergeTwoLists(lists[i],lists[i+1])
                  merged_lists.append(merged)

                else:
                    merged_lists.append(lists[i])
            
            lists = merged_lists

        return lists[0]


    def mergeTwoLists(self,list1,list2):
            dummy = ListNode()
            tail = dummy

            while list1 is not None and list2 is not None:
                if list1.val <=list2.val:
                    tail.next = list1
                    list1 = list1.next
                else:
                    tail.next = list2
                    list2 = list2.next
                #tail changed so move to added tail
                tail = tail.next
            
            #if one finishes
            if list1 is not None:
                tail.next =list1
            else:
                tail.next =list2
            
            return dummy.next


        # #take 1 by 1 
        # for i in lists:
        #     if currentListNode is None:
        #         currentListNode = i
        #         print(currentListNode.val)
        #     else:
        #         prev = None
        #         prev_currentListNode =None
        #         while i is not None and currentListNode is not None:
        #             if currentListNode.val >= i.val:
        #                 prev = i
        #                 i = i.next
        #             else:
        #                 # i greater than  so i-1 need to conenct to currentnodeval
        #                 prev.next =currentListNode
        #                 currentListNode = currentListNode.next
        #                 #mark i at beginning and move to next i check it again currentlistnodehead
                
        #         #smaller one attach to the other 

        #         if currentListNode is None:
        #             currentListNode.next = i
        #         else:
        #             i.next =currentListNode

        #         currentListNode

        

        