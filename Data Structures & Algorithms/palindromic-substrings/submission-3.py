class Solution:
    def countSubstrings(self, s: str) -> int:
        def is_palindrome(left, right):
            n_palindrome = 0
            while left >= 0 and right < len(s) and s[left] == s[right] :
                left-=1
                right+=1
                n_palindrome +=1

            return n_palindrome

        palindrome = 0

        for i in range(len(s)):
            for i0 in [0,1]:
                palindrome += is_palindrome(i,i+i0)

        return palindrome
