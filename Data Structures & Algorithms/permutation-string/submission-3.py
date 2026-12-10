class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        s1_char_frequency = {}
        for i in s1:
            if i in s1_char_frequency:
                s1_char_frequency[i] += 1
            else:
                s1_char_frequency[i] = 1
        
        # print("s1_char_frequency", s1_char_frequency)
        s2_char_frequency = {}
        s1_len = len(s1)
        left = 0
        right = 0

        for i in s2:
            # print("s2[left:right+1]", s2[left:right+1])
            # print("i", i)
            right += 1
            length = right - left

            if i in s2_char_frequency:
                s2_char_frequency[i] += 1
            else:
                s2_char_frequency[i] = 1

            # print("s2_char_frequency", s2_char_frequency)
            # print("length", length)
            if length == s1_len:
                if s1_char_frequency == s2_char_frequency:
                    return True
                
                s2_char_frequency[s2[left]] -= 1
                if s2_char_frequency[s2[left]] == 0:
                    del s2_char_frequency[s2[left]]
                left += 1
        return False 


