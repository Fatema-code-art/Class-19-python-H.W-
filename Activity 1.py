L=[45,90,28,46,60,67,61,58,100,105]

even_number=[]
odd_number=[]

for i in L:
    if i % 2==0:
        even_number.append(i)
    else:
        odd_number.append(i)

print("even numbers:", even_number)
print("odd numbers", odd_number)

