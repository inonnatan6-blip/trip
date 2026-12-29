import  ui
def handle_add_friend(friends:list):
    friend={}
    name = ui.read_name()
    friend["name"]=name 
    friends.append(friend)

    
