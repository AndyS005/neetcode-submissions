class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        current = []
        def back(i, total):
            if total == target:
                res.append(current[:])
                return 
            elif i == len(nums) or total > target:
                return

            
            current.append(nums[i])
            back(i, total + nums[i])
            current.pop()
            back(i + 1, total)

        back(0, 0)
        return res


