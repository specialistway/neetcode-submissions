class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #12345，12354，永远交换最后的，12435，12453，12534，12543，13245
        #如果有等于的直接跳过吧
        #像这样的题最后一定要考虑边界条件
        #我要把它讲出来让后上传B站！！或者开个直播，反正也没人看，先录也行
        n=len(nums)
        i=n-2
        while i>=0 and nums[i]>=nums[i+1]:
            i-=1
        if i>=0:
            j=n-1
            while nums[j]<=nums[i]:
                j-=1
            nums[i],nums[j]=nums[j],nums[i]
        l,r=i+1,n-1
        while l<r:
            nums[l],nums[r]=nums[r],nums[l]
            l+=1
            r-=1


       
        