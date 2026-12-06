def is_prime_number(num):
    half_num = num//2
    #print(num)
    for counter in range(2, half_num+1):
        #print(counter, num % counter)
        if num % counter == 0:
            return False

    return True

def generate_prime_number(number):
    for num in range(1, number+1):
        if num > 1 and is_prime_number(num):
            yield num

number = int(input("Enter your value: "))

for value in generate_prime_number(number):
    print(value)