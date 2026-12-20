# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseLink(self,l:Optional[ListNode])->Optional[ListNode]:
        #reverse直接在原位就可以
        pre=None
        cur=l
        while cur:
            Nxt=cur.next
            cur.next=pre
            pre=cur
            cur=Nxt
        return pre
    def add(self,l1,l2):
        #直接把上一道题拼过来就行了
        carry=0
        dummy=ListNode(0)
        cur=dummy
        while l1 or l2 or carry:
            v1=l1.val if l1 else 0
            v2=l2.val if l2 else 0

            v=carry+v1+v2
            carry=v//10
            v=v%10

            cur.next=ListNode(v)
            cur=cur.next
            l1=l1.next if l1 else None
            l2=l2.next if l2 else None
        return dummy.next

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #不可能倒着加的 因为要处理进位
        return self.reverseLink(self.add(self.reverseLink(l1),self.reverseLink(l2)))
        