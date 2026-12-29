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
                read_name()
    return name 
def read_choice():
    choice =input("C").strip().lower() 