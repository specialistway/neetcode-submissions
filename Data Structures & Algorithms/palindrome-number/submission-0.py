class Solution:
    def isPalindrome(self, x: int) -> bool:
        #two pointers 或者转换成str
        s=str(x)

        return s==s[::-1]
        