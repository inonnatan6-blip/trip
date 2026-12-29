import  ui
def handle_add_friend(friends:list,name:str):
    friend={}
    while not name.replace(" ", "").isalpha():
            print("name is invalid")
            ui.read_name()
    friend["name"]=name 
    friends.append(friend)

    
