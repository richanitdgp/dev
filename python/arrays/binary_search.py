"""
7. Binary Search — ⬜ assigned
Topic / pattern: Binary search
LeetCode equivalent: #704 Binary Search

Given a list of integers sorted in ascending order and a target, return the index of target, or -1 if it isn't present. Don't use bisect or list.index; write the loop yourself.

python
def search(nums: list[int], target: int) -> int:
    ...

Examples

search([-1, 0, 3, 5, 9, 12], 9)  -> 4
search([-1, 0, 3, 5, 9, 12], 2)  -> -1
search([5], 5)                   -> 0
search([], 3)                    -> -1

Challenge: O(log n). Be precise about the loop condition (< vs <=) and how left/right move. Off-by-one errors here are the classic interview trap.
"""

# Time complexity O(log n) and space complexity O(1)
def search(nums: list[int], target: int) -> int:
    if nums is None or len(nums) == 0:
        return -1

    left = 0
    right = len(nums) - 1

    while left <= right:
        # Use // operation to return a rounded integer after diving by 2.
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

def print_result(result: int, nums: list[int], target: int):
    if result == -1:
        print(f"Search failed in {nums}, could not find target {target}.")
    else:
        print(f"Search succeeded in {nums}, target {target} found at index {result}.")

if __name__ == "__main__":
    nums = [-1, 0, 3, 5, 9, 12]

    test_cases = [
        (nums, -1, 0),  # first element
        (nums, 12, 5),  # last element
        (nums, 9, 4),  # middle
        (nums, 2, -1),  # missing, falls between values
        (nums, -5, -1),  # smaller than everything
        (nums, 99, -1),  # larger than everything
        ([], 3, -1),  # empty list
        ([5], 5, 0),  # single element, found
        ([5], 4, -1),  # single element, missing
    ]
    for arr, target, expected in test_cases:
        result = search(arr, target)
        assert result == expected, f"{arr}, {target}: expected {expected}"
        print_result(result, arr, target)