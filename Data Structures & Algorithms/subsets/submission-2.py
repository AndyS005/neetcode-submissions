class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        current = []
        def back(i):
            if i >=  len(nums):
                res.append(current[:])
                return
            
            current.append(nums[i])
            back(i + 1)
            current.pop()

            back(i + 1)
        back(0)
        return res
