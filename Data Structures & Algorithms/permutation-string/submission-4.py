class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        # s1_char_frequency = {}
        s1_char_frequency = [0] * 26
        s2_char_frequency = [0] * 26
        for i in s1:
            index = ord(i) - ord('a')
            s1_char_frequency[index] += 1
            # if i in s1_char_frequency:
            #     s1_char_frequency[index] += 1
            # else:
            #     s1_char_frequency[index] = 1
        
        # print("s1_char_frequency", s1_char_frequency)
        # s2_char_frequency = {}
        s1_len = len(s1)
        left = 0
        right = 0

        for i in s2:
            # print("s2[left:right+1]", s2[left:right+1])
            # print("i", i)
            right += 1
            length = right - left
            index = ord(i) - ord('a')
            s2_char_frequency[index] += 1

            # if i in s2_char_frequency:
            #     s2_char_frequency[i] += 1
            # else:
            #     s2_char_frequency[i] = 1

            # print("s2_char_frequency", s2_char_frequency)
            # print("length", length)
            if length == s1_len:
                if s1_char_frequency == s2_char_frequency:
                    return True
                
                index = ord(s2[left]) - ord('a')
                s2_char_frequency[index] -= 1
                left += 1
        return False 


