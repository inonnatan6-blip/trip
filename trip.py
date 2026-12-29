import  ui
def handle_add_friend(friends:list,name:str):
    friend={}
    while not name.replace(" ", "").isalpha():
            print("name is invalid")
            ui.read_name()
    friend["name"]=name 
    friends.append(friend)

def handle_add_details_about_the_expenses(friends:list):
      name = input("who paid? ").strip().lower()
      for friend in friends: 
        if friend["name"] == name:
            reason_of_paying = input("for what? ").strip().lower()
            try:
                Amount = float(input("amount: "))
            except ValueError:
                print("value error")
            if Amount <= 0:
                print("amount must be positive")
                return    
                
            expenses = friend["expenses"]
            expenses[reason_of_paying] = expenses.get(reason_of_paying, 0) + Amount
            return
                   
        print("invalid name")