class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        occ = [0] * 26
        left = 0
        right = 0
        ans = 0
        max_occ = 0

        for right in range(len(s)):
            idx = ord(s[right]) - ord('A')
            occ[idx] += 1
            max_occ = max(max_occ, occ[idx])

            while(right - left + 1) - max_occ > k:
                occ[ord(s[left]) - ord('A')] -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans

 