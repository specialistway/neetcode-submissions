# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #我感觉刷多了之后反而没有方向了
        #到底是按专题刷呢
        #还是随机刷呢，但是你可以养成好习惯 没刷一道i就总结，归类，哎哎，我也不资道
        #如果先计算一个值，然后再建立linklist就是一个暴力的解法
        #会不会一遍拆一边建立呢，不用吧
        #我的 2*(n+m)
        #max(n,m)
        dummy=ListNode(0)
        cur=dummy
        carry=0
        while l1 or l2 or carry:
            v1=l1.val if l1 else 0
            v2=l2.val if l2 else 0

            v=v1+v2+carry
            carry=v//10
            v=v%10
            cur.next=ListNode(v)
            cur=cur.next

            l1=l1.next if l1 else None
            l2=l2.next if l2 else None
        return dummy.next
        