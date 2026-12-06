lower=int(input("Enter the Lower Limit: "))
upper=int(input("Enter the Upper Limit: "))
def binary_search(low,high,num,count):
    while(high >= low):
        mid=(low+high)//2
        if(num == mid):
            print(num,"guessed  in",count,"guesses" )
            break
        elif(num < mid):
            count=count+1
            return binary_search(low,mid-1,num,count)
        elif(num > mid):
            count=count+1
            return binary_search(mid+1,high,num,count)

for i in range(lower,upper+1):
    count=1
    binary_search(lower,upper,i,count)
