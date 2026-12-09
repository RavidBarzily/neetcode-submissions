class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sol = []

        def dfs(i, curr_sum, curr):
            if i == len(nums) or curr_sum > target:
                return

            if curr_sum == target:
                sol.append(curr.copy())
                return

            for j in range(i, len(nums)):
                if curr_sum + nums[j] <= target:
                    curr.append(nums[j])
                    dfs(j, curr_sum + nums[j], curr)
                    curr.pop()
                    
        dfs(0, 0, [])

        return sol

