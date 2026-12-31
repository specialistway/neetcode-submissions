class Solution:
    def partition(self,nums,left,right)->int:
        #pick a pivot
        mid=(left+right)>>1
        nums[mid],nums[left+1]=nums[left+1],nums[mid]
        #冒泡排序，交换法
        if nums[left]>nums[right]:
            nums[left],nums[right]=nums[right],nums[left]
        if nums[left+1]>nums[right]:
            nums[left+1],nums[right]=nums[right],nums[left+1]
        if nums[left]>nums[left+1]:
            nums[left],nums[left+1]=nums[left+1],nums[left]
        pivot=nums[left+1]
        i=left+1
        j=right
        while True:
            while True:
                i+=1
                #对的，等于也得交换
                if nums[i]>=pivot:
                    break
            while True:
                j-=1
                if nums[j]<=pivot:
                    break
            if i>j:
                break
            nums[i],nums[j]=nums[j],nums[i]
        nums[j],nums[left+1]=nums[left+1],nums[j]
        return j

    def quicksort(self,nums,left,right)->None:
        if right<=left+1:
            if right==left+1 and nums[right]<nums[left]:
                nums[right],nums[left]=nums[left],nums[right]
            return
        j=self.partition(nums,left,right)
        self.quicksort(nums,left,j-1)
        self.quicksort(nums,j+1,right)
    def sortArray(self, nums: List[int]) -> List[int]:
        #把 left left+1 right 给排一个序，然后选出pivot 并且放在left+1
        #i是大于等于pivot的，j是小于等于pivot的
        self.quicksort(nums,0,len(nums)-1)
        return nums

