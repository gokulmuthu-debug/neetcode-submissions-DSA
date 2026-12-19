# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size=0
        node=head
        while node:
            size+=1
            node=node.next
        kmax=size-n+1
        k=0
        prev=None
        node=head
        while node:
            k+=1
            if k==kmax:
                if k==1:
                    prev=head.next
                    return prev
                prev.next=node.next
                return head
            prev=node
            node=node.next
        return head