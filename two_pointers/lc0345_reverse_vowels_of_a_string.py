"""LeetCode 345. Reverse Vowels of a String (Easy)
Approach: Two pointers from both ends; each skips non-vowels, then the two vowels swap.
Time O(n), space O(n) for the list of characters.
"""


class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        chars = list(s)
        i, j = 0, len(chars) - 1
        while i < j:
            if chars[i] not in vowels:
                i += 1
            elif chars[j] not in vowels:
                j -= 1
            else:
                chars[i], chars[j] = chars[j], chars[i]
                i += 1
                j -= 1
        return "".join(chars)


if __name__ == "__main__":
    s = Solution()
    assert s.reverseVowels("IceCreAm") == "AceCreIm"
    assert s.reverseVowels("leetcode") == "leotcede"
    assert s.reverseVowels("xyz") == "xyz"
    assert s.reverseVowels("aA") == "Aa"
    print("lc345 ok")
