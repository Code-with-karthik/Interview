def countTriplet(arr, n1):
    """
    c1 = 0
    arr.sort()
    for i1 in range(n1-1, -1, -1):
        target = arr[i1]
        for j1 in range(i1):
            for k1 in range(j1+1, i1):
                print(i1, j1, k1)
                if target < arr[j1] + arr[k1]:
                    break
                if target == arr[j1] + arr[k1]:
                    c1 += 1
    return c1

    c1 = 0

    for i1 in range(n1-1):
        target = arr[i1]
        for j1 in range(i1+1, n1):
            for k1 in range(j1+1, n1):
                if target > arr[j1] + arr[k1]:
                    break
                if target == arr[j1] + arr[k1]:
                    c1+=1
                    print(arr[j1], arr[k1], i1, j1, k1)
    return c1
"""
    count=0
    arr.sort()
    length = len(arr)
    for num in range(length-1, -1,-1):
        p1 = 0
        p2 = num-1
        while(p1<p2):
            if arr[num] == arr[p1] + arr[p2]:
                count += 1
                p1 += 1
                p2 -= 1
            elif arr[num] > arr[p1] + arr[p2]:
                p1 += 1
            else: 
                p2 -= 1

    return count

arr = [1, 5, 3, 2]
length = 4

print(countTriplet(arr, length))
