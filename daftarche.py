contacts={}
while True:
    x=int(input("""Please choice   
                1.Add contact
                2.Show contacts
                3.Search contact
                4.Delete contact
                5.Exit
                """))
    if x==1 :
        name=input(" Add name :")
        number=input(" Add number :")
        contacts[name]=number
    if x==2:
        print (contacts)
    if x==3:
        search=input(" Please enter the contact's name")
        if search in contacts:
            print(contacts[search])
        else:
            print (" this name is not exist ")
    if x==4:
        dell=input(" Please enter the contact's name  ")
        if dell in contacts:
            del contacts[dell]
            print(" deleted")
        else:
            print(" not exist")
    if x==5:
        break
    