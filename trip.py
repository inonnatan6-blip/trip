import  ui

def handle_add_friend(friends:list):
    friend={"name":ui.read_name(), "expenses":{}}
    friends.append(friend)

def handle_add_details_about_the_expenses(friends:list,expens:list):
      name = ui.read_name()
      for friend in friends: 
        if friend["name"] == name:
            reason , amount = ui.read_amount()
            expens.append(reason)  
            expenses = friend["expenses"]
            if reason in expenses:
                 expenses[reason] += amount
            else:
                 expenses[reason] = amount
            return expens
                       
      print("invalid name")
def handle_Show_expenses(friends:list): 
    what = {}
    sum = 0
    for friend in friends:
        for key in friend["expenses"]:
                if key in what:
                    what[key]["sum"] += friend["expenses"][key]
                    what[key]["names"].append(friend["name"])
                else:
                     what[key] = {"sum":friend["expenses"][key], "names":[friend["name"]]}
                sum += friend["expenses"][key]
    ui.print_expences(what,sum)

def handle_Remove_expense(expans:list,friends:list):
     num = ui.read_numֿ()
     for friend in friends:
          for key in friend["expenses"]:
               if key == expans[num-1]:
                    del friend["expenses"][key]
    
                    
     

     
                

            
