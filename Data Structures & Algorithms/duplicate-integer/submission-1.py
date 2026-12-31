class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #more vote
        #没有顺序的吧
        #用一个set呗
        num_set=set()
        for num in nums:
            if num in num_set:
                return True
            num_set.add(num)
        return False
        #time O(n) space O(n)
        