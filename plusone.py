class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        arr=int(''.join(map(str, digits)))
        num=arr+1
        return [int(x) for x in str(num)]
        
