# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        li1, li2= l1, l2
        carry=0
        res=ListNode()
        head=res
        while li1 or li2:
            if li1: res.val+=li1.val
            if li2: res.val+=li2.val
            if carry: res.val, carry = res.val+1, 0
            if res.val>9: res.val, carry = res.val%10, 1
            if li1: li1=li1.next
            if li2: li2=li2.next
            if li1 or li2:
                nxt=ListNode()
                res.next=nxt
                res=nxt
        if carry!=0:
            node=ListNode(1)
            res.next=node
        return head