class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        #two binary search
        if n==0:
            return [-1,-1]
        #找第一次大于等于和最后一次小于等于
        def binarySearchL(target)->int:
            l,r=0,n-1
            while l<r:
                mid=l+r>>1
                if nums[mid]>=target:
                    r=mid
                else:
                    l=mid+1
            return l
        def binarySearchU(target)->int:
            l,r=0,n-1
            while l<r:
                mid=(l+r+1)>>1
                if nums[mid]<=target:
                    l=mid
                else:
                    r=mid-1
            return l
        left=binarySearchL(target)
        if nums[left]!=target:
            return [-1,-1]
        return [left,binarySearchU(target)]

        