amount = int(input("Enter your principle amount:"))
n1 = (amount//100)
n2 = (amount%100)//50
n3 = ((amount%100)%50)//10
print("The number of 100 rupees notes that can be withdrawn are:", n1)
print("The number of 50 rupees notes that can be withdrawn are:", n2)
print("The number of 10 rupees notes are:", n3)