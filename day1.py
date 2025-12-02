#%%
with open("./input/day1.txt") as f:
    codes = f.read().splitlines()
#%%
dial = list(range(100))
#%%
pos = 50
zeros = 0
for code in codes:
    if code[0] == "R":
        pos = (pos + int(code[1:])) % 100
    else:
        pos = (pos - int(code[1:])) % 100
    if pos == 0:
        zeros += 1
print(zeros)
#%%
pos = 50
zeros = 0
for code in codes:
    if code[0] == "R":
        for click in range(int(code[1:])):
            pos = (pos + 1) % 100
            if pos == 0:
                zeros += 1
    elif code[0] == "L":
        for click in range(int(code[1:])):
            pos = (pos - 1) % 100
            if pos == 0:
                zeros += 1
print(zeros)