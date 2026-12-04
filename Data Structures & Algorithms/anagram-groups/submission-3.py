class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [ strs ]

        memo = {}

        for i in range(len(strs)):
            alpha = ''.join(sorted(strs[i]))

            if alpha in memo:
                memo[alpha].append(strs[i])
            else:
                memo[alpha] = [ strs[i] ]

        res = []
        for k, v in memo.items():
            res.append(v)

        return res
        