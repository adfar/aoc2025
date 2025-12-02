#%%
with open("./input/day2.txt") as f:
    id_ranges = f.read().split(',')
#%%
for i, id in enumerate(id_ranges):
    id_ranges[i] = id.split('-')
#%%
id_ranges 