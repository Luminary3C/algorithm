
class Solution:
    def isValid(self, s: str) -> bool:
        sta = []
        left = ["(","[","{"]
        right = [")","]",'}']
        for ch in s:
            if ch in left:
                sta.append(ch)
            else:
                tmp = sta.pop() if sta else '#'
                index = right.index(ch)
                if tmp != left[index]:
                    return False
        return not sta