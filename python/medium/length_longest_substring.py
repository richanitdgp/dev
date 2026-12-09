"""
M2. Longest Substring Without Repeating Characters — ⬜ assigned
Topic / pattern: Sliding window (variable size) + set/dict
Builds on: Buy/Sell Stock (two pointers moving forward)
LeetCode equivalent: #3 Longest Substring Without Repeating Characters

Given a string s, return the length of the longest contiguous substring that contains no repeated characters.

python
def length_of_longest_substring(s: str) -> int:
    ...

Examples

length_of_longest_substring("abcabcbb")  -> 3    # "abc"
length_of_longest_substring("bbbbb")     -> 1    # "b"
length_of_longest_substring("pwwkew")    -> 3    # "wke" ("pwke" is not contiguous)

Constraints: 0 ≤ len(s) ≤ 5 × 10⁴; any printable characters, including spaces.
Challenge: Brute force checks every substring (O(n²) or worse). Do it in O(n) with a window [left, right] that grows on the right and shrinks on the left whenever a duplicate enters.
"""

# Function to return length of longest substring
# Time complexity O(n)
# Space complexity O(1)
"""def length_of_longest_substring(s: str) -> int:
    l = 0
    r = 0
    max_len = 0
    char_counts = [0] * 26

    for i in range(len(s)):
        index = ord(s[i]) - ord("a")

        # This char has not appeared in current substring yet.
        if char_counts[index] == 0:
            r = i
            max_len = max(max_len, r - l + 1)

        # This char is already present in current substring
        # Reset substring to start from the current character
        else:
            l = i
            r = i
            char_counts = [0] * 26

        char_counts[index] += 1

    return max_len
    """

# Time complexity O(n)
# Memory complexity O(k) for unique substring chars
def length_of_longest_substring(s: str) -> int:
    l = 0
    max_len = 0
    charSet = set()

    for r in range(len(s)):
        while s[r] in charSet:
            charSet.remove(s[l])
            l += 1

        charSet.add(s[r])
        max_len = max(max_len, r - l + 1)

    return max_len

if __name__=="__main__":
    test_cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        ("aeiou", 5),
        ("Monday", 6),
        ("dvdf", 3)
    ]

    for s, expected in test_cases:
        result = length_of_longest_substring(s)
        print(f"Input: {s}, expected: {expected}, actual: {result}")
        assert result == expected, f"[Failed test case] Input string: {s}, expected: {expected}, actual: {result}"
        print(f"Test case passed for string {s} with max length of {result}")