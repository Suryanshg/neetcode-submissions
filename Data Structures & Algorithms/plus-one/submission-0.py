class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        result = []
        carry = 1
        for d in digits[::-1]:
            result.append((d + carry) % 10)
            carry = (d + carry) // 10
        if carry:
            result.append(carry)
        return result[::-1]
            