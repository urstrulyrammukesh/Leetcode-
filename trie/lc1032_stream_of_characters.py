"""LeetCode 1032. Stream of Characters (Hard)
Approach: Trie of the reversed words; after each new letter, walk the trie backwards over the most recent letters
Time O(L) per query for longest word length L, space O(total word length).
"""


class StreamChecker:
    def __init__(self, words: list[str]):
        self.trie = {}
        self.maxlen = 0
        for w in words:
            node = self.trie
            for ch in reversed(w):
                node = node.setdefault(ch, {})
            node["$"] = True
            self.maxlen = max(self.maxlen, len(w))
        self.buf = []

    def query(self, letter: str) -> bool:
        self.buf.append(letter)
        if len(self.buf) > 2 * self.maxlen:
            self.buf = self.buf[-self.maxlen:]
        node = self.trie
        for i in range(len(self.buf) - 1, max(-1, len(self.buf) - 1 - self.maxlen), -1):
            node = node.get(self.buf[i])
            if node is None:
                return False
            if "$" in node:
                return True
        return False


if __name__ == "__main__":
    sc = StreamChecker(["cd", "f", "kl"])
    assert [sc.query(ch) for ch in "abcdefghijkl"] == [False, False, False, True, False, True, False, False, False, False, False, True]
    print("lc1032 ok")
