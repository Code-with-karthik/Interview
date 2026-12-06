#Optimize - Fizz Buzz - add continue
# number = 20

# for n in range(number+1):
#     answer = n
#     if n%3 == 0 and n%5 == 0:
#         answer = "Fizz Buzz"
#     elif n%3 == 0:
#         answer = "Fizz"
#     elif n%5 == 0:
#         answer = "Buzz"
#     print(answer)

#create a simple fast api project - a hello woeld project
# import fastapi import FastAPI
# import router

app = FastAPI()
app.get("/")
async def root():
    return {"message": "Hello World"}

#Pandas - print only ecen numbers
# list1 = [1,2,3,4,5,6]
# data = pd.Series(list1)

#Caching mechaninsm in Django

Get and Post - which one send data in the request  body?

difference
# apply
# filter
# map

def simple_gen(number):
    for i in range(number+1):
        if i % 2 == 0:
            yield i

breakpoint()
res = simple_gen(10)

#tool for debugging

