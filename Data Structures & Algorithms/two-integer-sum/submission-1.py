class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #所以不能排序啊 然后重复的也不可能是答案
        #字典
        prevDict={}
        for i,num in enumerate(nums):
            diff=target-num
            if diff in prevDict:
                return [prevDict[diff],i]
            prevDict[num]=i


        