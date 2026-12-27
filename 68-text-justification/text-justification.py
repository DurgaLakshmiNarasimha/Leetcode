from typing import List
class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        result = []
        i = 0
        n = len(words)
        while i < n:
            line_len = len(words[i])
            j = i + 1
            while j < n and line_len + 1 + len(words[j]) <= maxWidth:
                line_len += 1 + len(words[j])
                j += 1
            num_words = j - i
            line = ""
            if j == n or num_words == 1:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                total_chars = sum(len(w) for w in words[i:j])
                total_spaces = maxWidth - total_chars
                gaps = num_words - 1
                spaces_per_gap = total_spaces // gaps
                extra_spaces = total_spaces % gaps
                for k in range(gaps):
                    line += words[i + k]
                    line += " " * (spaces_per_gap + (1 if k < extra_spaces else 0))
                line += words[j - 1]
            result.append(line)
            i = j
        return result

        