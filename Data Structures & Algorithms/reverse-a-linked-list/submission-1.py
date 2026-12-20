# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode(head.val) if head else None

        while head and head.next:
            temp = ListNode(head.next.val, res)
            head = head.next
            res = temp

        return res