class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowel_set = set("aeiou")

        prefix_sum = [0 for _ in range(len(words) + 1)]
        current_sum = 0

        for i, word in enumerate(words):
            if word[0] in vowel_set and word[-1] in vowel_set:
                current_sum += 1
            prefix_sum[i + 1] = current_sum
        
        result = []
        for i, (l, r) in enumerate(queries):
            result.append(prefix_sum[r + 1] - prefix_sum[l])
        
        return result
        