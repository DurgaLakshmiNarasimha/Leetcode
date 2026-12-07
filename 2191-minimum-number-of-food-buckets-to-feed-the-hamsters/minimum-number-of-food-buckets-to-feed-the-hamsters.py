class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        while i < n:
            if hamsters[i] == '.':
                i += 1
                continue
            if i > 0 and hamsters[i - 1] == 'B':
                i += 1
                continue
            if i + 1 < n and hamsters[i + 1] == '.':
                buckets += 1
                hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                i += 2
            elif i > 0 and hamsters[i - 1] == '.':
                buckets += 1
                hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                i += 1
            else:
                return -1
        return buckets
