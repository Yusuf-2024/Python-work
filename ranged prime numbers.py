start=int(input("Enter the first number"))
end=int(input("Enter the second number"))

for num in range(start,end+1):
    if num>1:
            for i in range(2,num):
                    if num% i ==0:
                        print(num,"not prime")
                        break
            else:
                print(num,"Number is prime")