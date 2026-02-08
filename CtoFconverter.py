def convert(temp):
    if temp>= 35:
        print("It's really hot!")
    Farenheit = ( temp * 9/5) + 32
    message1 = " degrees Celsius are "
    message2 = "  degrees Farenheit."
    return str(temp) + message1 + str(Farenheit) + message2
    

cel = float(input("Enter a temperature in Celsius: "))



print(convert(cel))