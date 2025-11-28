
import datetime

class Manager:
    def __init__(self, filename="journal.txt"):
        self.filename = filename


    def add_entry(self):
        try:
            entry_text = input("\nEnter your journal entry:\n")
            timestamp = datetime.datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
            
            with open(self.filename, "a") as file:  
                file.write(f"{timestamp}\n{entry_text}\n\n")

            print("\nEntry added successfully!\n")

        except PermissionError:
            print("\nError: Permission denied while writing to the file.\n")


    def view_entry(self):
        print()
        try:
            with open(self.filename, "r") as file: 
                content = file.read().strip()

                if content == "":
                    print("No journal entries found. Start by adding a new entry!\n")
                else:
                    print("Your Journal Entries:")
                    print(content)
                    print()

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.\n")


    def search_entry(self):
        keyword = input("\nEnter a keyword or date to search: ")

        try:
            with open(self.filename, "r") as file:
                lines = file.read().split("\n\n")

            matches = []
            for entry in lines:
                if keyword.lower() in entry.lower():
                    matches.append(entry)

            print()

            if matches:
                print("Matching Entries:")
     
                for match in matches:
                    print(match + "\n")
            else:
                print(f"No entries were found for the keyword: {keyword}.\n")

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

  
    def delete_entry(self):
        if(self.filename == 0):
            print("\nNo journal entries to delete.\n")
            return

        confirm = input("\nAre you sure you want to delete all entries? (yes/no): ")
        if confirm.lower() == "yes":
            try:
                open(self.filename, "w").close()  
                print("\nAll journal entries have been deleted.\n")

            except PermissionError:
                print("\nError: Permission denied while deleting the file.\n")
        else:
            print("\nDeletion cancelled.\n")

def main():
    manager = Manager()

    while True:
        print("Welcome to Personal Journal Manager!")
        print("Please select an option:")
        print()
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = int(input("User Input: "))

        if choice == 1:
            manager.add_entry()

        elif choice == 2:
            manager.view_entry()

        elif choice == 3:
            manager.search_entry()

        elif choice == 4:
            manager.delete_entry()

        elif choice == 5:
            print("\nThank you for using Personal Journal Manager. Goodbye!\n")
            break

        else:
            print("\nInvalid option. Please select a valid option from the menu.\n")
main()
