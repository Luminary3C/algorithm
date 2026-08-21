#这一题的本质是，需要去除连续的/，同时遇到.抛弃，遇到..则需要删除前面的一级目录，可以用栈模拟操作
class Solution:
    def simplifyPath(self, path: str) -> str:
        path = path.split("/")
        sta = []
        for p in path:
            if p=="" or p==".":
                continue
            elif p=="..":
                if sta:
                    sta.pop()
            else:
                sta.append(p)
        return "/"+"/".join(sta)

if __name__=="__main__":
    path = "/home/user/Documents/../Pictures"
    test = Solution()
    res = test.simplifyPath(path)
    print(res)

