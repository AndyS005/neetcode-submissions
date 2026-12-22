class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = []
        current = []
        def backtrack():
            if len(current) == len(nums):
                res.append(current[:])
                return 
            
            for n in nums:
                if n in current:
                    continue 
                current.append(n)
                backtrack()
                current.pop()
            
        backtrack()
        return res

            
