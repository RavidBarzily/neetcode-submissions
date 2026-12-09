class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sol = []

        def dfs(i, curr_sum, curr):
            if i == len(nums) or curr_sum > target:
                return

            if curr_sum == target:
                sol.append(curr.copy())
                return
            
            curr.append(nums[i])
            dfs(i, curr_sum + nums[i], curr)
            curr.pop()
            dfs(i + 1, curr_sum, curr)

        dfs(0, 0, [])

        return sol

