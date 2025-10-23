print("List comprehension:")
numbers=[6,7,9,10,4,5]
even=[ i for i in numbers if i%2==0]
odd=[ i for i in numbers if i%2!=0]
print("Even numbers:",even)
print("Odd numbers:",odd)