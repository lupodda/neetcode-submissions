class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums)-1
        
        for i in range(len(nums)-1,-1,-1):
            if i+nums[i] >= goal:
                goal = i

        return goal == 0

        #TIME & SPACE COMPLEXITY
        # time: O(n)
        #space: O(1)

        # MAIN TAKEAWAYS
        # think in the reverse order especially if i feel stuck
        # read the problem carefully (I missed the "maximum")
        

        