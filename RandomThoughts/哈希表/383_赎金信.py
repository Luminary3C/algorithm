
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        sum = {}
        for char in magazine:
            sum[char] = sum.get(char, 0) + 1
        for char in ransomNote:
            if sum.get(char, 0) == 0:
                return False
            else:
                sum[char] = sum.get(char, 0) - 1
        return True
