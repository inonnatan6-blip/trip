import trip
import ui

def main():

    friends = []
    while True:

        ui.print_menu()
        choice = input("choose: ")
        if choice == "1":
            trip.handle_add_friend()
        elif choice == "2":
            pass    
        if choice == "0":
            break    


main()


