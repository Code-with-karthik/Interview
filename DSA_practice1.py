def SumOfArray(arr, sum, len):
    pointer_1 = 0
    pointer_2 = 1
    csum = arr[0]
    while pointer_2<=len:
        while csum>s and pointer_1<pointer_2-1:
            csum -= arr[pointer_1]
            pointer_1 += 1
        if csum == s:
            return [pointer_1+1, pointer_2]
        if pointer_2 < len:
            csum += arr[pointer_2]
        pointer_2 += 1
    return [-1]

array = [1,2,3,7,5]
n = 5
s = 1

print(SumOfArray(array, s, n))

"""
       #Write your code here
        csum = arr[0]
        start_pos = 0
        i = 1
        while i <= n:
            while csum > s and start_pos < i-1:
                csum = csum - arr[start_pos]
                start_pos += 1
            if csum == s:
                return [start_pos+1, i]
            if i < n:
                csum += arr[i]
            i += 1
        return [-1]
"""
