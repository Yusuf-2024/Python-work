num=int(input("Enter a number"))

if num<=1:
    print("The number is not a prime number")
else:
    for i in range (2,num):
        if num% i==0:
            print("Num is not a prime number")
            break
    else:
        print(num,"prime number")
