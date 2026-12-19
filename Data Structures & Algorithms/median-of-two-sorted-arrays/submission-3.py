class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A,B=nums1,nums2
        total=len(A)+len(B)
        half=total//2

        if len(B)<len(A):
            A,B=B,A
        
        l=-1
        r=len(A)-1
        while l<=r:
            i=l+r>>1
            j=half-i-2

            L1=A[i] if i>=0 else float("-infinity")
            R1=A[i+1] if i<len(A)-1 else float("infinity")
            L2=B[j] if j>=0 else float("-infinity")
            R2=B[j+1] if j<len(B)-1 else float("infinity")

            if L1<=R2 and L2<=R1:
                if total%2:#odd
                    return min(R1,R2)
                else:
                    return (min(R1,R2)+max(L1,L2))/2
            elif L1>R2:
                r=i-1
            else:
                l=i+1


                
