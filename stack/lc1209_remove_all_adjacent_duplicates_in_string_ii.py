"""LeetCode 1209. Remove All Adjacent Duplicates in String II (Medium)
Approach: Stack of [character, run length]; pop a run as soon as it reaches k
Time O(n), space O(n).
"""


class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1][0] == ch:
                stack[-1][1] += 1
                if stack[-1][1] == k:
                    stack.pop()
            else:
                stack.append([ch, 1])
        return "".join(ch * c for ch, c in stack)


if __name__ == "__main__":
    s = Solution()
    assert s.removeDuplicates("deeedbbcccbdaa", 3) == "aa"
    assert s.removeDuplicates("pbbcggttciiippooaais", 2) == "ps"
    assert s.removeDuplicates("abcd", 2) == "abcd"
    print("lc1209 ok")
