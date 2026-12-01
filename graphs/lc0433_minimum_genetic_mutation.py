"""LeetCode 433. Minimum Genetic Mutation (Medium)
Approach: BFS over genes: change one letter to A/C/G/T at a time, only through genes in the bank
Time O(8 * 4 * |bank|), space O(|bank|).
"""
from collections import deque


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank_set = set(bank)
        if endGene not in bank_set:
            return -1
        queue, seen = deque([(startGene, 0)]), {startGene}
        while queue:
            gene, steps = queue.popleft()
            if gene == endGene:
                return steps
            for i in range(len(gene)):
                for ch in "ACGT":
                    nxt = gene[:i] + ch + gene[i + 1:]
                    if nxt in bank_set and nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, steps + 1))
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.minMutation("AACCGGTT", "AACCGGTA", ["AACCGGTA"]) == 1
    assert s.minMutation("AACCGGTT", "AAACGGTA", ["AACCGGTA", "AACCGCTA", "AAACGGTA"]) == 2
    assert s.minMutation("AACCGGTT", "AACCGGTA", []) == -1
    print("lc433 ok")
