# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        if not list1:
            return list2
        if not list2:
            return list1

        if list1.val <= list2.val:
            mlist = list1
            list1 = list1.next
        else: 
            mlist = list2
            list2 = list2.next

        curr = mlist

        while list1 !=  None or list2 != None:
            if list1 == None:
                while list2 != None:
                    curr.next = list2
                    curr = curr.next
                    list2 = list2.next

            elif list2 == None:
                while list1 != None:
                    curr.next = list1
                    curr = curr.next
                    list1 = list1.next

            else:
                if list1.val <= list2.val:
                    curr.next = list1
                    curr = curr.next
                    list1 = list1.next
                else: 
                    curr.next = list2
                    curr = curr.next
                    list2 = list2.next
        
        return mlist