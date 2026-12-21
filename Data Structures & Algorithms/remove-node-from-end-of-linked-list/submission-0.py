# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        count = 1 if head else 0
        temp = head

        while temp and temp.next:
            temp = temp.next
            count += 1

        index = count - n
        if index == 0:
            return head.next
        temp = head
        
        for i in range(index-1):
            temp = temp.next

        temp.next = temp.next.next if temp.next else None

        return head
