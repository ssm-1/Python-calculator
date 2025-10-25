print('if elif else - Exercise')
# Create a calculator which handles +,-,*,/ and outputs answer based on the mode/ operator used
# Hint: use 3 separate inputs 
# Bonus: Extend functionality with extra mode so it also does celsius to fahrenheit conversion
# formula is: temp in C*9/5 + 32 = temp in f

print ("---- Welcome to the calculator application --- ")


a = int(input("First number: "))

b = input("Operator like +, -, *, / ")

c = int(input("Second number: "))

celsius = float(input("Enter the celsius temp: "))


if (b == "+"): 
    output = a + c
    print(f"Output of operation is {output}")

elif (b == "-"): 
    output = a - c
    print(f"Output of operation is {output}")


elif(b == "*"): 
    output = a * c
    print(f"Output of operation is {output}")

    
elif(b == "/"):
    output = a/c
    print(f"Output of operation is {output}")




fahrenheit = (celsius * (9/5)) + 32



print(f"The temperature in fahrenheit is {fahrenheit}")



