#预定义数组长度，从后往前填充

def replaceNumbers(s: str) -> str:
    res = []
    for char in s:
        if '0' <= char <= '9':
            res.append("number")
        else:
            res.append(char)
    return "".join(res)

if __name__=="__main__":
    s = input("")
    res = replaceNumbers(s)
    print(res)

