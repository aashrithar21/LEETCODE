# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None
class Solution(object):
    def hasCycle(self, head):
        hash_set = set()
        current = head
        while current:
            if current in hash_set:
                return True
            hash_set.add(current)
            current = current.next
        return False