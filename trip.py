import  ui

def handle_add_friend(friends:list,name:str):
    friend={}
    while not name.replace(" ", "").isalpha():
            print("name is invalid")
            ui.read_name()
    friend["name"]=name 
    friends.append(friend)

def handle_add_details_about_the_expenses(friends:list):
      name = ui.read_name()
      for friend in friends: 
        if friend["name"] == name:
            reason , amount = ui.read_amount()  
            expenses = friend["expenses"]
            if reason in expenses:
                 expenses[reason] += amount
            else:
                 expenses[reason] = amount
            return
                       
      print("invalid name")