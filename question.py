def sum_of_squares(a,b):
    sum=a**2+b**2
    diff=abs(a**2-b**2)
    return (sum,diff)

print(sum_of_squares(1,2))