class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        sol = curr_max = curr_min = nums[0]
        
        for i in range(1, len(nums)):
            curr_min, curr_max = min(curr_min * nums[i], curr_max * nums[i], nums[i]), max(curr_max * nums[i], curr_min * nums[i], nums[i])

            sol = max(sol, curr_max)
        
        return sol