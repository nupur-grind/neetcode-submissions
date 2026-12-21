class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # easier way than the last submission

        min_cost = float('inf')
        max_profit = 0

        for i in prices: 
            min_cost = min(min_cost, i)
            max_profit = max(max_profit, i - min_cost)
        
        return max_profit

        

        