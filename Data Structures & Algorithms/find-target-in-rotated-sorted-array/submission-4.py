class Solution:
    def search(self, nums: List[int], target: int) -> int:
        first, last = 0, len(nums) - 1
        while first <= last:
            curr = first + ((last - first) // 2)
            if nums[curr] == target:
                return curr
            if nums[first] <= nums[curr]:
                if nums[first] <= target < nums[curr]:
                    last = curr - 1
                else:
                    first = curr + 1
            else:
                if nums[curr] < target <= nums[last]:
                    first = curr + 1
                else:
                    last = curr - 1

        
        return -1

     