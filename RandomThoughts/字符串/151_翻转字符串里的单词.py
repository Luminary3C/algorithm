#不使用额外的空间
#1、移除多余空格（双指针法）
#2、翻转整个字符串
#3、翻转每个单词

class Solution:
    def reverseWords(self, s: str) -> str:
        # 1. 去除多余空格
        slist = list(s)
        slow, fast = 0, 0
        n_orig = len(s)

        # 跳过开头空格
        while fast < n_orig and slist[fast] == " ":
            fast += 1

        # 处理中间部分
        while fast < n_orig:
            if slist[fast] != " ":
                slist[slow] = slist[fast]
                slow += 1
                fast += 1
            else:
                if slow > 0 and slist[slow - 1] != " ":
                    slist[slow] = " "
                    slow += 1
                fast += 1

        # 去除末尾空格
        if slow > 0 and slist[slow - 1] == " ":
            slow -= 1

        slist = slist[0:slow]

        # 2. 反转整个字符串
        n = len(slist)  # 现在 n 表示处理后的长度

        def reverse_string(arr, l, r):
            while l < r:
                arr[l], arr[r] = arr[r], arr[l]
                l += 1
                r -= 1

        # 反转整个字符串
        reverse_string(slist, 0, n - 1)

        # 3. 反转每个单词
        begin = 0
        for i in range(n + 1):
            # 注意：必须先检查 i==n，否则会索引越界
            if i == n or slist[i] == " ":
                reverse_string(slist, begin, i - 1)  # 注意这里用 slist
                begin = i + 1

        return "".join(slist)

if __name__=="__main__":
    s = " the sky   is blue  "
    test=Solution()
    res = test.reverseWords(s)
    print(res)

