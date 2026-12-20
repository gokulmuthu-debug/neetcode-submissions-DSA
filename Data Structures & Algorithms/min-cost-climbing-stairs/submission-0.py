class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost)==0: return 0
        if len(cost)==1: return cost[0]
        if len(cost)==2: return min(cost[0], cost[1])
        prev1, prev2 = cost[0], cost[1]
        for i in range(2, len(cost)):
            cur=min(cost[i]+prev1, cost[i]+prev2)
            prev1=prev2
            prev2=cur
        return min(prev1, prev2)