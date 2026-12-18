# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # low expectations
        prev=head
        cur=head.next
        while cur:
            nv=math.gcd(prev.val,cur.val)
            newNode=ListNode(nv,cur)
            prev.next=newNode
            prev=cur
            cur=cur.next
        return head




        