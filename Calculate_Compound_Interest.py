p = int(input("Enter the Principal Amount :"))
r = int(input("Enter the Rate os Interest :"))
t = int(input("Enter the Time in Years :"))

amount = p * (1 + r / 100) ** t

ci = amount - p

print("Compound Interest is :", ci)
print("Total Amount is :", amount)