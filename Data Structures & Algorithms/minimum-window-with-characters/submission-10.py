class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ''

        t_char_freq = {}

        for char in t:
            t_char_freq[char] = t_char_freq.get(char, 0) + 1

        required = len(t_char_freq)
        formed = 0

        window_freq = {}

        left = 0
        min_length = float('inf')
        min_start = 0

        for right, char in enumerate(s):

            window_freq[char] = window_freq.get(char, 0) + 1

            if char in t_char_freq and window_freq[char] == t_char_freq[char]:
                formed += 1

            while formed == required:

                length = right - left + 1

                if length < min_length:
                    min_length = length
                    min_start = left

                left_char = s[left]
                window_freq[left_char] -= 1

                if (
                    left_char in t_char_freq
                    and window_freq[left_char] < t_char_freq[left_char]
                ):
                    formed -= 1

                left += 1

        return '' if min_length == float('inf') else s[min_start:min_start + min_length]