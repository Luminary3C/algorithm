#当重复次数大于10，利用公式k = k*10+int(s[i])计算
class Solution:
    def decodeString(self, s: str) -> str:
        i = 0
        def decode():
            nonlocal i
            res = ""
            k = 0
            while i < len(s):
                ch = s[i]
                i+=1
                if ch.isalpha():
                    res+=ch
                elif ch.isdigit():
                    k = k*10+int(ch)
                elif ch=="[":
                    res+=decode()*k #递归拼接
                    k = 0
                else:#"]"
                    break
            return res

        return decode()
