height=int(input("What is your height? "))

if height>3:
    print("can ride")
    age=int(input("What is your age? "))
    if age<12:
       print("please pay 150 Rs.")
    elif age<=18:
        print("please pay 250 Rs. ")
    else:
       print("please pay 500 Rs.")
else:
    print("can't ride")
    print("bye")