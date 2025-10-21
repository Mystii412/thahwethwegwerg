fruits = ['aple', 'oran' , 'nanner' , 'nut']
vegetables = ['cell', 'carot', 'taters']
meats = ['chicn', 'fis', 'turky']

groceries = [fruits, vegetables, meats]

print(groceries[1][2])
print(groceries[2][2])
"""
grid = [
    ['bell', 'taco', 'image']
    ['idk jit','parry', 'johm']
    ['e', 'e', 'e'] 
]

for row in grid:
    for col in row:
        print(col.ljust(20), end='')
    print()
"""

numpad = (
    (1,2,3),
    (4,5,6),
    (7,8,9),
    ('*',0,'#')
)

for row in numpad:
    for num in row:
        print(num,end=' ')
    print()