length = int(input("Whats the length in ft? "))
width = int(input("Whats the width in ft? "))
costSq = int(input("Whats the cost per squarefoot? "))

area = length*width
perimeter = width*2 + length*2
cost = costSq*length*width


print("area:",area)
print("perimiter:",perimeter)
print("cost:",cost)