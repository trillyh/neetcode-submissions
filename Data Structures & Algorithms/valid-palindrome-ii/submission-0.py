class Solution:
    def validPalindrome(self, s: str) -> bool:
        if self.isPalindrome(s):
            return True

        l, r = 0, len(s)-1
        while s[l] == s[r]:
            l+=1
            r-=1
        left = s[l+1:r+1]
        right = s[l:r]
        return (self.isPalindrome(left) or self.isPalindrome(right))
            

    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s)-1
        while l <= r:
            if s[l] != s[r]:
                return False

            l+=1
            r-=1
        return True

