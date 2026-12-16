# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeElements(self, head, val):
        result = ListNode()
        temp = result
        result.next = head
        check = head 
        while check:
            if check.val == val:
                while check and check.val == val:
                    check = check.next
                temp.next = check
            if check :
                temp = temp.next
                check = check.next
        return result.next