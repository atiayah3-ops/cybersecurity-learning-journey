name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    print("Access granted")
elif age < 18:
    print("Access denied")

if age == 18:
    print("You just became eligible!")
