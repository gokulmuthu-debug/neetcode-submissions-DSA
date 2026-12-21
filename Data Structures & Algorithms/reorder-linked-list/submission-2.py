# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head):
        prev=None
        cur=head
        while cur:
            nxt=cur.next
            cur.next=prev
            prev=cur
            cur=nxt
        return prev
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next: return None
        prev=slow=fast=mid=head
        while fast and fast.next:
            prev=slow
            slow=slow.next
            fast=fast.next.next
        mid=slow
        if fast:
            mid=slow.next
            prev=slow
        prev.next=None
        end=self.reverseList(mid)
        res=ListNode(0)
        h=res
        while head and end:
            res.next=head
            head=head.next
            res=res.next
            res.next=end
            end=end.next
            res=res.next
        if head: res.next=head
        if end: res.next=end
        head=h.next