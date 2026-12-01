"""LeetCode 38. Count and Say (Medium)
Approach: Start from "1" and build each next term by run-length encoding the previous one:
for every run of the same digit, write the run length then the digit.
Time O(n * L) where L is the length of the terms, space O(L).
"""


class Solution:
    def countAndSay(self, n: int) -> str:
        term = "1"
        for _ in range(n - 1):
            out = []
            i = 0
            while i < len(term):
                j = i
                while j < len(term) and term[j] == term[i]:
                    j += 1
                out.append(str(j - i) + term[i])
                i = j
            term = "".join(out)
        return term


if __name__ == "__main__":
    s = Solution()
    assert s.countAndSay(1) == "1"
    assert s.countAndSay(2) == "11"
    assert s.countAndSay(3) == "21"
    assert s.countAndSay(4) == "1211"
    assert s.countAndSay(5) == "111221"
    print("lc38 ok")
