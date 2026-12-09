class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_frequency = {}
        left = 0
        right = 0
        max_length = 0
        max_frequency = 0
        for i in s:
            # print("left", left)
            # print("right", right)
            right += 1
            if i in char_frequency:
                char_frequency[i] += 1
            else:
                char_frequency[i] = 1
            
            # print("char_frequency", char_frequency)
            length = right - left
            max_frequency = max(max_frequency, char_frequency[i])
            if length - max_frequency > k:
                char_frequency[s[left]] -= 1
                if char_frequency[s[left]] == 0:
                    del char_frequency[s[left]]
                left += 1
            else:
                # print("length", length)
                # print("max_length", max_length)
                if max_length < length:
                    max_length = length
        return max_length