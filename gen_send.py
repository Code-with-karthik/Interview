def running_average():
    total = 0.0
    count = 0
    average = None
    while True:
        # 1. The generator pauses here and yields the current average.
        # 2. When .send() is called, the input goes into 'num'.
        num = yield average

        if num is None:
            break  # Allows exiting the loop cleanly
        total += num
        count += 1
        average = total / count
# --- How to use it ---

# 1. Initialize the generator
avg_calc = running_average()

# 2. Prime the generator (Crucial Step!)
# You must advance it to the first yield before you can send data.
first_output = next(avg_calc)  # Or avg_calc.send(None)
print(f"Initial yield: {first_output}")  # Outputs: None

# 3. Send values back into the generator
print(avg_calc.send(10))  # num becomes 10. Yields average: 10.0
print(avg_calc.send(20))  # num becomes 20. Yields average: 15.0
print(avg_calc.send(30))  # num becomes 30. Yields average: 20.0

# 4. Clean up
avg_calc.close()
