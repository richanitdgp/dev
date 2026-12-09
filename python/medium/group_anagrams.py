"""
M1. Group Anagrams: hashing with a computed key

Builds on: Two Sum

Given a list of lowercase words, group together the words that are anagrams of each other.

python
def group_anagrams(words: list[str]) -> list[list[str]]: ...

group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
  -> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]   # groups can be in any order
group_anagrams([""])   -> [[""]]

The key question: what value do all anagrams of a word have in common? Find one that works and give its cost. Then find a second one that doesn't need sorting. Hint: there are only 26 letters.
"""
from collections import defaultdict

# Function to group anagrams in given list of words
# Time complexity O(m * n) where m: number of words in list and n: average word size
# Space complexity O(m * n) - worst case no anagrams - m keys in dict with n word size value for each.
def group_anagrams(words:list[str]) -> list[list[str]]:
    anagrams_dict = defaultdict(list)

    for word in words:
        # Initialize char count key for each word within initial count of each char as 0
        char_count = [0] * 26

        for ch in word:
            # get the index of current character based on ASCII value relative to "a"
            index = ord(ch) - ord("a")

            # Increment the char count at that index
            char_count[index] += 1

        # Convert the char_count array which is mutable into a tuple key which is immutable.
        key = tuple(char_count)

        # Append the current word into anagrams_dict value for its corresponding key.
        anagrams_dict[key].append(word)

    # Return the values for anagrams_dict since it will contain lists of anagrams.
    return list(anagrams_dict.values())

if __name__ == "__main__":
    test_cases = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]),
        ([], []),
        ([""], [[""]]),
        (["mon", "tue", "wed"], [['mon'], ['tue'], ['wed']]),
        (["eat", "eat"], [['eat', 'eat']])
    ]

    for words, expected in test_cases:
        actual = group_anagrams(words)
        assert actual == expected, f"[Failed test case] {actual} != {expected}"
        print(f"Words list for grouping anagrams: {words}")
        print(group_anagrams(words))