
#先通过split对空格间隔的单词进行差分，然后同理进行双向映射
#需要先验证哈希表中是否已经存在该key
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        hash_p = {}  # 记录 word -> pattern
        hash_w = {}  # 记录 pattern -> word

        for p, w in zip(pattern, words):
            # 2. 先判断映射关系：如果已存在但对应不上，返回 False
            if (w in hash_p and hash_p[w] != p) or (p in hash_w and hash_w[p] != w):
                return False

            # 建立双向映射
            hash_p[w] = p
            hash_w[p] = w

        return True


