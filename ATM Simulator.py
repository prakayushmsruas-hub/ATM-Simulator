import time
Balance=5000
Deposits=[5000]
Withdrawals=[]
def check_bal():
    print(f"Current Balance:₹{Balance}")
    
def deposit():
    global Balance
    deposit_amount=int(input("Enter the amount to add:"))
    print("Processing...")
    time.sleep(2)
    print(f"Successfully deposited ₹{deposit_amount} to your account.")
    Balance+=deposit_amount
    Deposits.append(deposit_amount)
    
def withdraw():
    global Balance
    withdrawl_amount=int(input("Enter the amount you want to withdraw:"))
    if withdrawl_amount<=Balance:
        print("Processing...")
        time.sleep(2)
        print(f"₹{withdrawl_amount} successfully wihdrawed")
        Balance-=withdrawl_amount
        Withdrawals.append(withdrawl_amount)
    else:
        print("Processing...")
        time.sleep(1)
        print("⚠️Balance is lower than your withdrawl amount!")    

def Transaction_history():
    print("loading...")
    time.sleep(1)
    print("===== Transaction History =====")
    print("\nDeposited")
    for deposit in Deposits:
        print(f"+{deposit}")
    print("\nWithdrawls")    
    for withdraws in Withdrawals:
        print(f"-{withdraws}")
    check_bal()       
    
def menu():
        time.sleep(2)
        print("\n========== ATM ==========")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit\n")

while True:
    try:
        menu()
        choice=int(input("Choose from (1/2/3/4/5):"))
        if choice==1:
            check_bal()
        elif choice==2:
            deposit()
        elif choice==3:
            withdraw()
        elif choice==4:
            Transaction_history()
        else:
            break            
    except ValueError:
        print("Enter from (1/2/3/4/5) ONLY!")
