import math

'''
You have 10 feet of PVC pipe and are looking to
make a triangular banner to adverse your lemonade stand.
Create a program where you ONLY enter where you want to
make the two cuts, and the three sides of the resulng
triangle will be displayed and the area of the triangle will be
given. (Hint: Looking up Heron’s Formula will save you from
having to re‐invent mathemacs all on your own) 
'''

cut1 = int(input("where do you want cut 1"))
cut2 = int(input("where do you want cut 2(remainging pipe)"))
remainingPipe = 10
cut3 = remainingPipe - cut1 - cut2

print("cut1",cut1)
print("cut2",cut2)
print("cut3",cut3)

## A = √s(s−a)(s−b)(s−c)

s = 10/2
area = math.sqrt(s*(s-cut1)*(s-cut2)*(s-cut3))
print("area",area)