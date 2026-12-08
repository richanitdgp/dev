'''
Problem 3: Balanced Brackets (Stack)

Given a string containing only ()[]{}, return True if it's valid. A string is valid when:

every opening bracket is closed by the same type of bracket,
brackets close in the correct order, and
every closing bracket has a matching opening bracket.
python
def is_valid(s: str) -> bool:
    ...

Examples

is_valid("()[]{}")   -> True
is_valid("([{}])")   -> True
is_valid("(]")       -> False
is_valid("([)]")     -> False
is_valid("(")        -> False

Hint (read only if you're stuck): The most recently opened bracket is always the one that must close next.
'''

def is_valid(s: str) -> bool:
    stack = []

    for char in s:
        match char:
            case '(' | '[' | '{':
                stack.append(char)
            case ')':
                if not stack or stack.pop() != '(':
                    return False
            case ']':
                if not stack or stack.pop() != '[':
                    return False
            case '}':
                if not stack or stack.pop() != '{':
                    return False

    return len(stack) == 0

if __name__ == "__main__":
    test_cases = [
        ("()[]{}", True),
        ("([{}])", True),
        ("(]", False),
        ("([)]", False),
        ("(", False),
        ("{[()]}", True),
        ("{[(])}", False),
        ("", True),  # empty string is valid
    ]

    for s, expected in test_cases:
        result = is_valid(s)
        assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
        print(f"Test string: '{s}'")
        print(f"Expected result: {expected}")
        print(f"Result: {result}")