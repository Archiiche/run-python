gn = float(input(" Enter a number between 1 and 20 : "))
gc = input(" Enter a color : ")

number = 11
color = "red"

if gn == number and gc == color : 
    print(" You've found both the secret number and the secret color! ")
elif gn == number or gc == color : 
    print("You found at least one of the secrets!")
else :
    print("You didn't find any of the secrets! ")
    print("Better luck netx time!")

print("Try again!")