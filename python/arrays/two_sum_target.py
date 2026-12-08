'''
Problem 1: Pair With Target Sum (Hashing)

You're given a list of integers nums and an integer target. Return the indices of the two numbers that add up to target. There is exactly one valid answer, and you can't use the same element twice.

python
def two_sum(nums: list[int], target: int) -> list[int]:
    ...

Examples

two_sum([2, 7, 11, 15], 9)  -> [0, 1]
two_sum([3, 2, 4], 6)       -> [1, 2]
two_sum([3, 3], 6)          -> [0, 1]

Constraints: 2 ≤ len(nums) ≤ 10⁴. Values can be negative.
Challenge: The obvious nested loop takes O(n²) time. Can you do it in O(n)?
'''

def two_sum(nums: list[int], target: int) -> list[int]:
    # Create a hash map to store the indices of the numbers
    # As we iterate through nums, we check if the complement (target - num) exists in the hash map
    # This helps us find the two indices in a single pass through the list.
    # Time complexity:  O(n), Space complexity: O(n).
    index_hash_map = {}

    for index, num in enumerate(nums):
        complement = target - num
        if complement in index_hash_map:
            return [index_hash_map[complement], index]

        index_hash_map[num] = index

    return []

if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    result = two_sum([2, 7, 11, 15], 9)
    assert result == [0, 1], f"Expected [0, 1], but got {result}"
    print(f"Indices of the two numbers in {nums} that add up to {target}: {result}")

    nums = [3, 2, 4]
    target = 6
    result = two_sum([3, 2, 4], 6)
    assert result == [1, 2], f"Expected [1, 2], but got {result}"
    print(f"Indices of the two numbers in {nums} that add up to {target}: {result}")

    nums = [3, 3]
    target = 6
    result = two_sum([3, 3], 6)
    assert result == [0, 1], f"Expected [0, 1], but got {result}"
    print(f"Indices of the two numbers in {nums} that add up to {target}: {result}")

    nums = [-1, -2, -3, -4]
    target = -6
    result = two_sum([-1, -2, -3, -4], -6)
    assert result == [1, 3], f"Expected [1, 3], but got {result}"
    print(f"Indices of the two numbers in {nums} that add up to {target}: {result}")

    nums = [0, 4, 3, 0]
    target = 0
    result = two_sum([0, 4, 3, 0], 0)
    assert result == [0, 3], f"Expected [0, 3], but got {result}"
    print(f"Indices of the two numbers in {nums} that add up to {target}: {result}") 