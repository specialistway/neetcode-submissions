class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #首先 所有的非0的数字要搬到前面来
        #k是写的指针 i是读的指针,当i<n的时候就读完了，读完了之后，就把k后面都写成0
        n=len(nums)
        k=i=0
        while i<n:
            if nums[i]:
                nums[k]=nums[i]
                # i+=1
                k+=1
            i+=1
            #如果它就是0那就直接跳过就行了
        while k<n:
            nums[k]=0
            k+=1

        