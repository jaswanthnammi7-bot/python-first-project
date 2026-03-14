#def add(*numbers,name):#(1,2,3,4,5,6,8)
  #  c=0
 #   print(numbers)
#    print(name)
    #for i in numbers:
     #   c +=i
      #  print(f"sum is {c}")

#add(1,2,name="jaswanth")
#add(6,5,6)
#3add(1,2,3,4,5,6,8)



def info_person(*args,**kwargs):
    for key,value in kwargs.items():
        print(key,value)
    print(args)
info_person(1,2,name="ram",age=30,dept="bsc")
info_person(1,2,3,name="shyam",dept="bsc")
        
multiply (2,3,-6,8)
multiply(2,5,6,4,8,9)
        
        