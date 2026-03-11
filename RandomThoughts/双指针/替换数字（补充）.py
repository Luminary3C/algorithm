#双指针法，且需要从后往前填充
def replaceNumbers(s: str) -> str:
    num = 0
    for char in s:
        if "1"<=char<="9":
            num+=1
    slist = list(s)
    slist.extend([""]*(num*5))
    s_index=len(s)-1
    s_list_index=len(slist)-1
    while s_index>=0:
        if "1"<=s[s_index]<="9":
            for char in "rebmun":
                slist[s_list_index] = char
                s_list_index-=1
        else:
            slist[s_list_index] = s[s_index]
            s_list_index -= 1
        s_index-=1
    return "".join(slist)
