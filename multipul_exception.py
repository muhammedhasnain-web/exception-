try :
    num1 , num2 = eval(input("enter two number") )
    result =  num1 / num2  
    print(result) 

except ZeroDivisionError :
    print("division by 0 in not posible ") 

except SyntaxError :
    print("enter a number seprated by , ") 

except :
    print("worng input ")

else :
    print("no exception ")

finally :
    print("it will execute no matter what happen ")
