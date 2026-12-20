class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #half-i-2
        #如果是短的会发生啥 i超过了half
        #如果是长的 i<=half-1,[-1,j-1]
        #-1 half+1-2=half-1
        if len(nums2)<len(nums1):
            nums1,nums2=nums2,nums1
        n,m=len(nums1),len(nums2)
        total=n+m
        half=(n+m)//2#因为这里是下取整，所以右边的会多一个出来
        #二分短的
        l,r=-1,len(nums1)-1
        while l<=r:
            i=l+r>>1
            j=half-2-i
            #这样子确定了的话就保证了总数是对的，下面就只要保证大小关系是对的就行了
            #其实就是要把所有数都排个序
            #然后找中间值的，但是很巧妙的是，i左边选多少就决定了j左边选多少
            L1=nums1[i] if i>=0 else float("-inf")
            R1=nums1[i+1] if i<n-1 else float("inf")
            L2=nums2[j] if j>=0 else float("-inf")
            R2=nums2[j+1] if j<m-1 else float("inf")

            if L1<=R2 and L2<=R1:
                if total%2:
                    #odd
                    return min(R1,R2)
                else:
                    return (max(L1,L2)+min(R1,R2))/2
            elif L1>R2:
                #说明指针需要往左移
                r=i-1
            else:
                l=i+1


                



        