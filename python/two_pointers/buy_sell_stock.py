'''
4. Best Day to Buy and Sell — ⬜ assigned
Topic / pattern: Arrays, one-pass tracking of a running minimum
LeetCode equivalent: #121 Best Time to Buy and Sell Stock

prices[i] is a stock's price on day i. Choose one day to buy and a later day to sell. Return the maximum profit you can make. If no profit is possible, return 0.

python
def max_profit(prices: list[int]) -> int:
    ...

Examples

max_profit([7, 1, 5, 3, 6, 4])  -> 5    # buy at 1, sell at 6
max_profit([7, 6, 4, 3, 1])     -> 0    # prices only fall
max_profit([2])                 -> 0

Constraints: 1 ≤ len(prices) ≤ 10⁵.
Challenge: O(n) time, O(1) space, a single pass.
'''

def max_profit(prices: list[int]) -> int:
    maxProfit = 0
    left = 0
    right = 1

    while right < len(prices):
        if prices[left] < prices[right]:
            profit = prices[right] - prices[left]
            maxProfit = max(maxProfit, profit)
        else:
            left = right
        right += 1

    return maxProfit

if __name__ == "__main__":
    test_cases = [
        ([], 0),                 # empty input
        ([7, 1, 5, 3, 6, 4], 5),  # buy at 1, sell at 6
        ([7, 6, 4, 3, 1], 0),     # prices only fall
        ([5, 5, 5], 0),          # flat prices
        ([2, 4, 1], 2),          # a new minimum after the best sale must not break the answer
        ([2], 0),                 # single price
        ([1, 2], 1),              # simple increase
        ([3, 2, 6, 5, 0, 3], 4)   # buy at 2, sell at 6
    ]

    for prices, expected in test_cases:
        result = max_profit(prices)
        assert result == expected, f"Failed for {prices}: expected {expected}, got {result}"
        print(f"****** Max profit for prices {prices} is: {result}")