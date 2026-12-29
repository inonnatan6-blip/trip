import trip
import ui
<<<<<<< HEAD

def main():

    friends = []
    while True:

        ui.print_menu()
        choice = input("choose: ")
        if choice == "1":
            trip.handle_add_friend()
        elif choice == "2":
            trip.handle_add_details_about_the_expenses()
               
        if choice == "0":
            break    



main()


