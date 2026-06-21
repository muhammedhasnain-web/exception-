walid = False
while  not walid :
    try :
        n = int(input("enter a number ")) 
        while n%2 == 0 :
            print("bye") 
        walid = True 
    except ValueError :
        print("inwaild")


