class Solution:
    def isHappy(self, n: int) -> bool:
        slow = n
        fast = self.sumOfSquare(n)

        while slow != fast:

            slow = self.sumOfSquare(slow)
            fast = self.sumOfSquare(self.sumOfSquare(fast))
        if fast == 1:
            return True
            
        return False
            

    def sumOfSquare(self, n):
        output = 0
        while n:
            digit = n % 10
            output += digit **2
            n //= 10
        return output
        