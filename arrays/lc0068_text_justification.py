"""LeetCode 68. Text Justification (Hard)
Approach: Greedily pack words into a line; spread the extra spaces evenly with the leftover going to the leftmost gaps; last line is left-justified
Time O(total characters), space O(maxWidth).
"""


class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        out, i, n = [], 0, len(words)
        while i < n:
            j, length = i, 0
            while j < n and length + len(words[j]) + (j - i) <= maxWidth:
                length += len(words[j])
                j += 1
            gaps = j - i - 1
            if j == n or gaps == 0:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                q, r = divmod(maxWidth - length, gaps)
                line = ""
                for t in range(i, j - 1):
                    line += words[t] + " " * (q + (1 if t - i < r else 0))
                line += words[j - 1]
            out.append(line)
            i = j
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.fullJustify(["This", "is", "an", "example", "of", "text", "justification."], 16) == ["This    is    an", "example  of text", "justification.  "]
    assert s.fullJustify(["What", "must", "be", "acknowledgment", "shall", "be"], 16) == ["What   must   be", "acknowledgment  ", "shall be        "]
    print("lc68 ok")
