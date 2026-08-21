from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        act = {"+","-","*","/"}
        sta = []
        for token in tokens:
            if token in act:
                num2 = sta.pop()
                num1 = sta.pop()
                if token=="+":
                    sta.append(num1+num2)
                if token == "-":
                    sta.append(num1-num2)
                if token == "*":
                    sta.append(num1*num2)
                if token == "/":
                    sta.append(num1 // num2 if num1 * num2 >= 0 else -(-num1 // num2))
            else:
                sta.append(int(token))
        return sta.pop()

