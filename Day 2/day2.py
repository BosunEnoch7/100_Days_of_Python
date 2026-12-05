print(len("Hello"))

# Subscripting
print("Hello"[-5])
print("Hello"[0])

# String
print("123" + "345")

# Integer = Whole number
print(123 + 345)

# Large Integers
print(123_345_678)

# Float = Floating point number
print(3.14159)

# Boolean
print(True)
print(False)

#Type Checking
print(type(12_34))
print(type("123"))
print(type(34.567))
print(type(False))

# Type conversion
name_of_User = input("Enter your name")
lenght_of_User_Name = len(name_of_User)

#print("Number of letters in your name: " + len(input("Enter your name"))) #TypeError (concatenating int to str)

    # checking the type
print(type(name_of_User))
print(type(lenght_of_User_Name))

    #converting "int" to "str" by using str()
print("Number of letters in your name: " + str(lenght_of_User_Name))
# Or print("Number of letters in your name: " + str(len(input("Enter your name"))))

# Mathematics In Python
print(3 +3)
print(5 - 4)
print (4 * 3)
print(4 ** 3)
print(10 / 2)
print(10 // 2)

# PEMDAS-LR (Parenthesis, Exponents, Multiplication, Division, Addition, Substraction) calcultation starts from left to right.
# ()
# **
# * OR /
# + OR -

print(3 * 3 + 3 / 3 - 3)

# Mathemtical manipulation
Height = 17.5
Weight = 5.2

BMI = (Height / Weight) ** 2
print(BMI)
print(round(BMI))
print(round(BMI, 4))

# F-String using f"{}"
print(f"{Height}")
print(f"Your height is: {Height}, Your weight is = {Weight}")

# Short test
a = int("5") / int(2.7)
print(a)
print(type(a))
