class Solution:
    def longestPalindrome(self, s: str) -> str:
        l = len(s)
        res_len = 0
        res_index = 0

        def check_palindrome(left, right):
            nonlocal res_len, res_index
            while left >= 0 and right < l and s[left] == s[right]:
                if right-left+1 > res_len:
                    res_len = right-left+1
                    res_index = left
                
                left -= 1
                right +=1
            # return res_len, res_index
            
            # return left, right
    
        for i in range(l):
            left = right = i
            # res_len, res_index = check_palindrome(left, right)
            check_palindrome(left, right)

            left = i
            right = i+1
            # res_len, res_index = check_palindrome(left, right)
            check_palindrome(left, right)

        return s[res_index: res_index+res_len]
            
