print("Welcome to XYZ bank ATM")

trial = 0

while trial <= 5:
    
    # Customer input block
    name = input("Account name: ").lower()
    pin = input("Enter your PIN: ")
    
    # Customer services block
    if name == "momoh" and pin == "2008":
        
        # Service List
        print("Welcome, ", name)
        print("Press 1 for withdrawals")
        print("press 2 for balance check")
        print("press 3 for transfers")
        print("Press 4 for customer care services")
        print("press 0 to exit")
        
        # account balance
        balance = 4000
        
        choice = input("Option: ")
        
        
        # Selection Logic block for withdrawals
        if choice == "1":
            withdraw = int(input("How much do you want to withdraw: "))
            
            # Inner logic block
            if withdraw > balance:
                print("Insufficient funds!")
                
            elif balance >= withdraw:
                balance -= withdraw
                print("Your balance is,", str(balance))
                
            else:
                print("invalid entry")
                trial += 1
            
            
        # Selection Logic block for balance
        elif choice == "2":
            print("Your balance is,", str(balance))
            
            
        # Selection Logic block for balance
        elif choice == "3":
            print("Not available")
            
            
        # Selection Logic block for balance
        elif choice == "4":
            print("Call 080XYZBANKING")
            
            
        # Selection Logic block for balance
        elif choice == "0":
            break
        
        
    # Incorrect credential block
    else:
        if name != "momoh" and pin != "2008":
            print("Incorrect credentials. Try again")
            trial += 1
        
        