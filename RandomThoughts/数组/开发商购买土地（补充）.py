# 读取第一行：n 和 m
data = list(map(int, input().split()))
n, m = data[0], data[1]

# 初始化结构
hor = [0 for _ in range(n)]
ver = [0 for _ in range(m)]
data2 = [[0 for _ in range(m)] for _ in range(n)]  # n行 m列
sum = 0

# 循环读取接下来的 n 行数据
for i in range(n):
    # 读取新的一行数据（第 i+1 行）
    try:
        row_data = list(map(int, input().split()))
    except EOFError:
        # 如果在读取 n 行之前文件结束，说明输入格式错误或文件不完整
        break

    for j in range(m):
        # 确保读取的行有足够的列数 m
        if j < len(row_data):
            value = row_data[j]
            data2[i][j] = value
            hor[i] += value
            sum += value
        else:
            # 数据列数不足 m，应根据题目要求处理，这里简单跳过
            break

# 接下来计算 ver, res 的逻辑保持不变
for j in range(m):
    for i in range(n):
        ver[j] += data2[i][j]
tmp = 0
res = sum
for i in range (n):
    tmp += hor[i]
    res = min(res, abs(sum-2*tmp))
tmp = 0
for i in range(m):
    tmp += ver[i]
    res = min(res, abs(sum-2*tmp))
print(res)

