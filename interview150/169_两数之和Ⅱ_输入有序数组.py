from typing import List
#双指针法，left,right指向首尾，和大于target则左移右指针，小于则右移左指针

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers)-1
        while left<right:
            tmp = numbers[left]+numbers[right]
            if tmp == target:
                return [left+1, right+1]
            elif tmp<target:
                left+=1
            else:
                right-=1