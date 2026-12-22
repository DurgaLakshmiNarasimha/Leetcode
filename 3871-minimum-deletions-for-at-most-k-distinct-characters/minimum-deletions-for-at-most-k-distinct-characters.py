class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(s.count(c) for c in set(s))
        if len(freq) <= k:
            return 0
        return sum(freq[:len(freq) - k])
