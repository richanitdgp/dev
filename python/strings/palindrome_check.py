'''
Problem 2: Palindrome Check (Two Pointers)

Given a string s, return True if it reads the same forwards and backwards. Before checking, ignore case and remove every character that isn't a letter or digit.

python
def is_palindrome(s: str) -> bool:
    ...

Examples

is_palindrome("A man, a plan, a canal: Panama")  -> True
is_palindrome("race a car")                      -> False
is_palindrome(" ")                               -> True   # empty after cleaning

Challenge: Write it two ways. First, a one-line Pythonic version. Second, a two-pointer version that uses O(1) extra space and never builds a cleaned copy of the string. Interviewers often ask for the second one.
'''

def is_palindrome_one_line_pythonic(s: str) -> bool:
    # One-line Pythonic version O(n) time complexity, O(n) space complexity.
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]

def is_palindrome_two_pointer(s: str) -> bool:
    # Two-pointer version O(n) time complexity, O(1) space complexity.
    
    i = 0
    j = len(s) - 1

    while i < j:
        if not s[i].isalnum():
            i += 1
        elif not s[j].isalnum():
            j -= 1
        elif s[i].lower() != s[j].lower():
            return False
        else:
            i += 1
            j -= 1

    return True

if __name__ == "__main__":
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),  # empty after cleaning
        ("No 'x' in Nixon", True),
        ("Was it a car or a cat I saw?", True),
        ("Not a palindrome", False)
    ]

    for s, expected in test_cases:
        result_one_line = is_palindrome_one_line_pythonic(s)
        result_two_pointer = is_palindrome_two_pointer(s)
        assert result_one_line == expected, f"One-line version failed for '{s}': expected {expected}, got {result_one_line}"
        assert result_two_pointer == expected, f"Two-pointer version failed for '{s}': expected {expected}, got {result_two_pointer}"
        print(f"\n********* Test string: '{s}'")
        print(f"Expected result: {expected}")
        print(f"\nOne-line Pythonic result: {result_one_line}")
        print(f"Two-pointer result: {result_two_pointer}")
