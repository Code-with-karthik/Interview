def add_inputs(s1, s2):
    if type(s1) != type(s2):
        raise ValueError("Both inputs must be of the same type.")
    if type(s1) not in [str, int]:
        raise ValueError("Not supportted for these values.")
    return s1 + s2

result = add_inputs(1, 2)
print(result)
result = add_inputs("for", "word")
print(result)
result = add_inputs("kl", 4)
print(result)
