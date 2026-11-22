class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        one, two = 0, 0 
        for i in range(len(cost) - 1, -1, -1):
            new = cost[i] + min(one, two)
            two, one = one, new
        return min(one, two)


        