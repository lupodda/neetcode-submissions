class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float("-inf")
        current_sum = float("-inf")

        # nums=   [-9,-10,1,5,4] sum = 3

        for num in nums:
            if current_sum > 0: # if current_sum+num > num: is more explicit

                current_sum+=num
            else:
                current_sum = num
            max_sum = max(max_sum, current_sum)
        
        return max_sum

        #cs = -9
        #cs = -10
        #cs = 1
        #cs = 6
        #cs = 10


#Input: nums = [2,-3,4,-2,2,1,-1,4]




# if current_sum+num > num:
#   current_sum+=num
# else:
#   current_sum = num
# max_sum = max(max_sum, current_sum)


# nums=[-2,1,-3,4,-1,2,1,-5,4] sum = 1
# nums=   [1,-3,4,-1,100,1,-5,4] sum = 3
# nums=     [-3,4,-1,2,1,-5,4] sum = 2
# nums=        [4,-1,2,1,-5,4] sum = 5
# nums=          [-1,2,1,-5,4] sum = 1
# nums=             [2,1,-5,4] sum = 2


        