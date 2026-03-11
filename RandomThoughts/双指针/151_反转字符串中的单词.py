#实现方法：去除多余空格（双指针实现）。
#整体反转+单词局部反转
class Solution:
    def reverseWords(self, s: str) -> str:
        def reversePartial(s, left, right):
            while left<right:
                s[left], s[right] = s[right], s[left]
                left+=1
                right-=1

        s_list= list(s)
        slow, fast = 0, 0
        while fast < len(s):
            if s_list[fast]!=" ":
                s_list[slow] = s_list[fast]
                slow+=1
                fast+=1
            else:
                if slow>0 and s_list[slow-1]!=" ":
                    s_list[slow] = " "
                    slow+=1
                fast+=1
        if s_list[-1] == " ":
            s_list = s_list[0:slow-1]
        else:
            s_list = s_list[0:slow]
        reversePartial(s_list, 0, len(s_list)-1)

        slow, fast = 0, 0
        while fast<=len(s_list):
            if fast==len(s_list) or s_list[fast]==" ":
                reversePartial(s_list, slow, fast - 1)
                slow = fast + 1
                fast += 1
            else:
                fast += 1

        return "".join(s_list)

if __name__=="__main__":
    s = "the sky is blue"
    test = Solution()
    res = test.reverseWords(s)
    print(res)