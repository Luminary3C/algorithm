#哈希表key对应元素， val对应在数组中的下表
#数组存增加或删除的元素，删除通过和尾部元素交换实现，避免移动大大量数组元素
import random

class RandomizedSet:

    def __init__(self):
        self.nums = []
        self.index = {}

    def insert(self, val: int) -> bool:
        if val in self.index:
            return False

        self.index[val] = len(self.nums)
        self.nums.append(val)

        return True

    def remove(self, val: int) -> bool:
        if val not in self.index:
            return False

        # 要删除元素的下标
        idx = self.index[val]

        # 数组最后一个元素
        last = self.nums[-1]

        # 把最后一个元素放到待删除位置
        self.nums[idx] = last
        self.index[last] = idx

        # 删除最后一个元素
        self.nums.pop()
        del self.index[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)