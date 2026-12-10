class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        s1_char_frequency = [0] * 26
        s2_char_frequency = [0] * 26
        for i in s1:
            index = ord(i) - ord('a')
            s1_char_frequency[index] += 1

        s1_len = len(s1)
        left = 0
        right = 0

        for i in s2:
            right += 1
            length = right - left
            index = ord(i) - ord('a')
            s2_char_frequency[index] += 1

            if length == s1_len:
                if s1_char_frequency == s2_char_frequency:
                    return True
                
                index = ord(s2[left]) - ord('a')
                s2_char_frequency[index] -= 1
                left += 1
        return False 


