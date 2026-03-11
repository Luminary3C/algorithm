#字符串不可变，需要采用list结构进行处理
class Solution:
    class Solution:
        def reverseStr(self, s: str, k: int) -> str:
            t = list(s)

            for i in range(0, len(t), 2 * k):
                # 2. 利用切片直接对列表局部进行原地修改
                # t[i : i+k] 是前 k 个字符，通过 [::-1] 反转后赋值回去
                t[i: i + k] = t[i: i + k][::-1]

            # 3. 将列表合并回字符串
            return "".join(t)

