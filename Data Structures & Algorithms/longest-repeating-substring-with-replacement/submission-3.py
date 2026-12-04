class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) <= 1:
            return len(s)

        memo = collections.defaultdict(int)
        longest = 1
        left = 0
        right = 1

        memo[s[left]] += 1

        while right < len(s):
            memo[s[right]] += 1
            right += 1

            maxf = 0
            for val in memo.values():
                if val > maxf:
                    maxf = val

            if (right - left) - maxf <= k:
                longest = max(longest, right - left)
            else:
                memo[s[left]] -= 1
                left += 1

        return longest
