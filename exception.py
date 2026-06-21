try :
    a = int(input("enter a number ")) 
    print("the enterd number is " , a ) 
except ValueError as ex :
    print("the enterd value is wornge ") 
    print(ex)
