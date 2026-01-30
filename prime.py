lower = int(input("Enter a Lower range: "))
upper = int(input("Enter a Upper range: "))
print("The Prime Number number from ",lower,"to ",upper,"are - ")

for number in range(lower,upper+1):
    if number>1:
        for demo in range(2,number):
            if (number % demo) == 0:
                break
        else:
            print(number)

