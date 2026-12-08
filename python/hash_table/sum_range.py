'''
5. Range Sum Queries — ⬜ assigned
Topic / pattern: Prefix sums
LeetCode equivalent: #303 Range Sum Query – Immutable

Build a class that takes a list of integers once, then answers many queries of the form "what is the sum of nums[left] through nums[right], inclusive?"

python
class RangeSum:
    def __init__(self, nums: list[int]):
        ...

    def sum_range(self, left: int, right: int) -> int:
        ...

Examples

rs = RangeSum([-2, 0, 3, -5, 2, -1])
rs.sum_range(0, 2)  -> 1     # -2 + 0 + 3
rs.sum_range(2, 5)  -> -1    # 3 - 5 + 2 - 1
rs.sum_range(0, 5)  -> -3

Constraints: up to 10⁴ queries.
Challenge: Summing the slice on every query is O(n) per query. Make each query O(1) after O(n) setup.
'''

class RangeSum:
    def __init__(self, nums: list[int]):
        # Precompute the prefix sums to allow O(1) range sum queries.
        # Prefix sum at index i is the sum of all elements from index 0 to i.
        # O(n) time complexity for setup, O(1) for each query.
        self.prefix_sum = []
        for i in range(0, len(nums)):
            if i == 0:
                self.prefix_sum.append(nums[i])
            else:
                self.prefix_sum.append(self.prefix_sum[i - 1] + nums[i])

    def sum_range(self, left: int, right: int) -> int:
        # The sum from left to right is the difference between the prefix sums.
        if (left -1 < 0):
            return self.prefix_sum[right]
        else:
            return self.prefix_sum[right] - self.prefix_sum[left - 1]

if __name__ == "__main__":
    rs = RangeSum([-2, 0, 3, -5, 2, -1])
    assert rs.sum_range(0, 2) == 1, f"Expected 1, but got {rs.sum_range(0, 2)}"
    print(f"Sum of range (0, 2): {rs.sum_range(0, 2)}")  # Output: 1

    assert rs.sum_range(2, 5) == -1, f"Expected -1, but got {rs.sum_range(2, 5)}"
    print(f"Sum of range (2, 5): {rs.sum_range(2, 5)}")  # Output: -1

    assert rs.sum_range(0, 5) == -3, f"Expected -3, but got {rs.sum_range(0, 5)}"
    print(f"Sum of range (0, 5): {rs.sum_range(0, 5)}")  # Output: -3