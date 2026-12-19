class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        if len(s) == 1:
            return 1
        left = 0
        right = 0
        ans = 0

        my_set = set()

        while right < len(s):
            while s[right] in my_set:
                my_set.remove(s[left])
                left += 1
            my_set.add(s[right])
            ans = max(ans, right - left + 1)
            right += 1
        return ans