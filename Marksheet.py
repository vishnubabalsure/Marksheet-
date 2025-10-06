print("Marksheet".center(50)) 

name1=input("Enter Name:")
print("Enter Successfully".center(50))

print("Enter marks (out of 100):")

sub1=int(input("Math:"))
sub2=int(input("Science:"))
sub3=int(input("English:"))
sub4=int(input("Physics:"))
sub5=int(input("Chemistry:"))

# Calculate total and average
total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5

# Display results
print("Result".center(50))
print(f"Name: {name1}")
print(f"Total Marks: {total}/500")
print(f"Average Marks: {average:.2f}")
