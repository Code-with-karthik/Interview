1. Write a asynchronous code.
2. What is module
3. What is package
    3.1. module vs package
4. What is linear data structure
5. how to connect to a sql server and extract data and add it to dataframe?
7. Pandas 
8. Unit testing in python
9. how to create scalable code
10. Diff == and is
11. Mutable & immutable
12 Different classes of python: Meta, masterclass
13. context manager in python
14. Memory management in python
15. Garbage collector in python


def process(column, replace_string):
    data = """
    MPA VSS VDD VSS W=0 l=1
    MNA VDD VDD VCC W=1 l=1 
    """
    (original, replace) = replace_string.split(":")
    split_data = data.split("\n")
    new_string = ""
    for row in  split_data:
        row = row.strip()
        words = row.split(" ")
        try:
            if words[column] == original:
                words[column] = replace
        except:
            continue
        word = ""
        if words: word = ' '.join(words)
        new_string += "\n"+ word

    return new_string

upd_data = process(1, "DEST:TEST")
print(upd_data)
expected_data = """
    MPA VSS TEST VSS W=0 l=1
    MNA VDD TEST VCC W=1 l=1 
"""


# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.

#[[(1,2,3,"abcdef")],["125",54165,"sdhgv"],8,9,6,7]

given_list = [[(1,2,3,"abcdef")],["125",54165,"sdhgv"],8,9,6,7]

collect_ints=[]
while True:
    element = given_list.pop()
    while type(element) is list or type(element) is tuple:
        element = given_list.pop()
    print(type(element) is int)
    if type(element) is int:
        collect_ints.append(element)
    #print(element, given_list)
    if not given_list:
        break
#print(collect_ints)

webservices vs APIs vs websites
Why oops, abstraction
Diffrent types of APIs
Rest APIS vs others
