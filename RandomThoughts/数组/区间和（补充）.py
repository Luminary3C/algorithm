from typing import List


def sum(Array:List[int], Interval:List[int]):
    preSum = [0 for _ in range(len(Array)+1)]
    for i in range(len(Array)):
        preSum[i+1]=preSum[i]+Array[i]
    left, right = Interval[0], Interval[1]
    return preSum[right+1] - preSum[left]

if __name__ == "__main__":
    n = int(input())
    Array = [0 for _ in range(n)]
    for i in range(n):
        Array[i] = int(input())
    while True:
        try:
            line = input().strip()
            if not line:  # 空行则退出
                break
            Interval = list(map(int, line.split()))
            print(sum(Array, Interval))
        except EOFError:  # 处理输入结束
            break