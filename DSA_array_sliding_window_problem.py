"""
def subArraySum(arr, n, s):
    arr=arr
    find_sum=s
    j1=0
    subarray_sum=0
    for vi in range(n):
        subarray_sum += arr[vi]
        if subarray_sum==find_sum:
            return [j1+1, vi+1]
        if subarray_sum>find_sum:
            for j2 in range(j1, vi):
                subarray_sum -= arr[j2]
                j1 += 1
                if subarray_sum < find_sum:
                    break
                if subarray_sum==find_sum:
                    return [j2+2, vi+1]
    return [-1]
"""
#a1=[142,112,54,69,148,45,63,158,38,60,124,142,130,179,117,36,191,43,89,107,41,143,65,49,47,6,91,130,171,151,7,102,194,149,30,24,85,155,157,41,167,177,132,109,145,40,27,124,138,139,119,83,130,142,34,116,40,59,105,131,178,107,74,187,22,146,125,73,71,30,178,174,98,113]
#n1=74
#s1=254
#a1=[1,2,3,7,8,7]
#s1=22
#n1=6
#a1 = [135,101,170,125,79,159,163,65,106,146,82,28,162,92,196,143,28,37,192,5,103,154,93,183,22,117,119,96,48,127,172,139,70,113,68,100,36,95,104,12,123,134]
#n1=42
#s1=468
#print(subArraySum(a1, n1, s1))
#https://practice.geeksforgeeks.org/problems/subarray-with-given-sum-1587115621/1

class Solution:
    def subArraySum(self,arr, n1, s1): 
       #Write your code here
        csum = 0
        start_pos = 0
        i1 = 0
        while i1 < n1:
            csum += arr[i1]
            while csum > s1 and start_pos <= i1:
                csum -= arr[start_pos]
                start_pos += 1
            if csum == s1:
                return [start_pos+1, i1+1]
            i1 += 1
        return [-1]

solution = Solution()

a1=[1, 2, 3, 4]
n1=4
s1=0
print(solution.subArraySum(a1,n1,s1))
