import trip
import ui

def main():

    friends = []
    expans = []
    while True:

        ui.print_menu()
        choice = input("choose: ")
        if choice == "1":
            trip.handle_add_friend(friends)
        elif choice == "2":    
            trip.handle_add_details_about_the_expenses(friends)
        elif choice == "3":
            trip.handle_Show_expenses(friends)
        elif choice == "4":
            trip.conclution_balance(friends)
        elif choice == "5":
                    pass      
        if choice == "0":
            break    


        print(friends)
main()


