numbers=[1,2,3,4,5,6,7,8,9,10]
#collect all even numbers form list 
even_numbers=[]
for num in numbers:
    if num%2==0:
        even_numbers.append(num)
        print(even_numbers)
# using lambda 
even_numbers=list(filter(lambda n:n%2==0,numbers))
print(even_numbers)
# for loop
even_numbers=[num for num in numbers if num%2==0]
print(numbers)
print(even_numbers)

