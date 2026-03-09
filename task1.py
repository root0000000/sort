x1 = int(input('x1 = '))
x2 = int(input('x2 = '))
y1 = int(input('y1 = '))
y2 = int(input('y2 = '))

p1 = (x1, y1)

p2 = (x2, y2)

import math

def odleglosc(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    print(math.sqrt((x2-x1)**2 + (y2-y1)**2))


odleglosc(p1, p2)