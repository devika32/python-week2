contact_book={

}

while(True):
    print("\n-----------CONTACT BOOK---------------\n")
    print("1.ADD CONTACT")
    print("2.VIEW ALL CONTACTS")
    print("3.SEARCH CONTACT")
    print("4.DELETE CONTACT")
    print("5.QUIT")
    choice=input("ENTER YOUR CHOICE")
    if(choice=="1"):
        name=input("ENTER THE NAME U WANT TO ADD IN THE CONTACT BOOK")
        ph_no=input("ENTER THE PHONE NO OF THE CONTACT NAME ")
        contact_book[name]=ph_no
    elif choice=="2":
        print(contact_book)
    elif choice=="3":
        name=input("ENTER THE CONTACT NAME WHICH U WANT TO SEARCH")
        if name in contact_book:
            print(f"Found! {name} : {contact_book[name]}")
        else:
             print("Contact not found!")
    elif choice=="4":
        name=input("ENTER THE CONCTACT NAME WHICH U WANT TO DELETE")
        del contact_book[name]
    else:
        break



    
