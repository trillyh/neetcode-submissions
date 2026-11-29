class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        wordL = ''
        wordR = '' 

        l, r = 0, len(s)-1
        while l < r:
            wordL = s[l]
            wordR = s[r]

            s[l] = wordR
            s[r] = wordL

            l+=1
            r-=1
