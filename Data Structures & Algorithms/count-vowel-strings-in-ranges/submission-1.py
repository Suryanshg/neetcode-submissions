class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = set("aeiou")

        prefix_sums = [0 for _ in range(len(words) + 1)]
        current_sum = 0
        for i, w in enumerate(words):
            if w[0] in vowels and w[-1] in vowels:
                current_sum += 1
            prefix_sums[i + 1] = current_sum
        
        result = []
        for i, (l, r) in enumerate(queries):
            result.append(prefix_sums[r + 1] - prefix_sums[l])

        return result 