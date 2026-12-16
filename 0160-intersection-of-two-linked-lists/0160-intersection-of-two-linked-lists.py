# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        slow = headA 
        fast = headB 
        while fast !=  slow:
            fast = fast.next if fast else headA
            slow = slow.next if slow else headB
    
        #    if slow == fast:
         #       return slow
        return slow