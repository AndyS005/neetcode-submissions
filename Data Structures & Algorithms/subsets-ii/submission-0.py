class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        current = []
        res = []
        nums.sort()
        def backtrack(i):
            if i == len(nums):
                res.append(current[:])
                return

            current.append(nums[i])
            backtrack(i + 1)
            current.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1)

        backtrack(0)
        return res
        