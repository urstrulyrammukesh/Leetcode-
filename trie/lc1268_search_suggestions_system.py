"""LeetCode 1268. Search Suggestions System (Medium)
Approach: Build a trie where every node keeps up to 3 lexicographically smallest words that pass
through it (insert words in sorted order). Then walk the trie letter by letter.
Hinglish: words ko sort karke trie mein daalo; har node par pehle 3 words save kar lo, wahi suggestions hain.
Time O(total letters + |searchWord|), space O(total letters).
"""


class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        root = {}
        for word in sorted(products):
            node = root
            for ch in word:
                node = node.setdefault(ch, {"#": []})
                if len(node["#"]) < 3:
                    node["#"].append(word)
        res, node = [], root
        for ch in searchWord:
            node = node.get(ch) if node else None
            res.append(node["#"] if node else [])
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.suggestedProducts(["mobile", "mouse", "moneypot", "monitor", "mousepad"], "mouse") == [
        ["mobile", "moneypot", "monitor"], ["mobile", "moneypot", "monitor"],
        ["mouse", "mousepad"], ["mouse", "mousepad"], ["mouse", "mousepad"]]
    assert s.suggestedProducts(["havana"], "havana") == [["havana"]] * 6
    assert s.suggestedProducts(["havana"], "tatiana") == [[]] * 7
    print("lc1268 ok")
