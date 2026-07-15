# this is a program of bank of individual account of transaction IN ATM machine.............

current_balance=50000
Security_pin="1234"
choice=input("do you want to login itself-yes/no--  ").lower()

if (choice=='yes'):
    pin=input("enter your security pin--")

    if (pin==Security_pin):
        print("Login Successfully.")
        print("which type of transaction do you want to do- press")
        print("Press 1 for Deposit money.")
        print("Press 2 for Withdrawn money.")
        print("Press 3 for balance enquiry.")

        press=input(" 1 , 2 , 3 ")

        if(press=="1"):
            print("You have selected Deposite Money.")
            Deposit_Amount=int(input("How much amount do you want to deposit -- Rs ",))               
            y=current_balance + Deposit_Amount
            print("Now your total balane will be--","Rs",y)

        
        elif(press=="2"):
            print("You have selected Withdrawn money.")
            Withdrawn_Amount=int(input("How much amount do you want to withdrawn  Rs "))

            if( Withdrawn_Amount<=current_balance):
                y=current_balance-Withdrawn_Amount
                print("Now your available balance is -- Rs ",y)

            else:
                print("Insufficient Balance.")
                print("Please enter amount less than  -- Rs ",current_balance)

        
        elif(press=="3"):
            print("You have selected Balance Enquiry.")
            print("You have total  Rs ",current_balance, " amount in this account.")

        else:
            print('Press from given options only.')

        print("Thank You for transaction.")

    else:
        print("Invalid pin.")
        print("Please try again.")

elif(choice=='no'):
    print(' OK \n Thank You for visiting.')

else:
    print('Please type yes or no only')        