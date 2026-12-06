import re
n="WER1-1-1-1"
p3=bool(re.match(r"(?!.*(\d)(-?\1){3})", n))

"""
sample ouputs:
p3 returns true for below strings:
karthik
karthik2
1karthik
p3 returns false for below strings:
karthik2-2-2-2
karthik2222
aada2222
"""

new_counter = [(1,2),(3,4),(5,6),(7,8),(9,10),(10,11, 1 (2,34))]

new_counter = sorted(new_counter, key=lambda x:x[1])