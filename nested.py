num=int(input("enter the num :"))
if(num<0):
    print("num is negative")
elif(num>0):
    if(num<=100):
        print("num is between 0-100")
    elif(num>100 and num<=500):
        print("num is between 100-500")
    else:
        print("num is greater than 500")
else:
    print("num is 0")
