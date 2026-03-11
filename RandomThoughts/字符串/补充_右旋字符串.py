#不使用额外空间，在本串上操作
#整体翻转加局部翻转
def rightRotate(s:str, k:int)->str:
    return s[len(s)-k:]+s[:len(s)-k]

if __name__=="__main__":
    s = "abcdefg"
    k = 2
    res = rightRotate(s, k)
    print(res)