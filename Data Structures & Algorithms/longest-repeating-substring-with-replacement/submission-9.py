class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        hash = defaultdict(int)
        freq = 0
        for r in range(len(s)):
            hash[s[r]] += 1
            freq = max(freq, hash[s[r]])
            while (r-l+1) - freq > k:
                hash[s[l]] -= 1
                l += 1
        return r-l+1
     