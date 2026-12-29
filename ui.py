def print_menu()-> None:
    print("1. Add friend")
    print("2. Add expense")
    print("3. Show expenses")
    print("4. Show balances")
    print("5. Remove expense")
    print("6. Settle up")
    print("0. Exit")
def read_name()->str:
    name =input("Name:").strip().lower()
    while not name.replace(" ", "").isalpha():
                print("name is invalid")
    return name 

def read_amount():
    while True:
        reason_of_paying = input("for what? ").strip().lower()
        try:
            Amount = float(input("amount: "))
        except ValueError:
            print("value error")
            continue

        if Amount <= 0:
            print("amount must be positive")
            continue
        return reason_of_paying, Amount   
def print_expences(what:dict,sum:int):
    for key in what:
          print(f'{key}: {what[key]["sum"]} ({", ".join(what[key]["names"])})') 
    print(f'Total: {sum}')              

