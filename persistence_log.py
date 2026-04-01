import os

FILE_NAME = "database.txt"


def save_blocker():
    blocker = input("Drop your blocker here, let's fix it: ")
    with open(FILE_NAME, "a") as file:
        file.write(blocker + "\n")
    print("Blocker saved... Keep pushing!")


def fetch_blockers():
    if os.path.exists(FILE_NAME):
        print("\n- Here are your blockers...")
        with open(FILE_NAME, "r") as file:
            blockers = file.readlines()
        if blockers:
            for i, blocker in enumerate(blockers, 1):
                print(f"{i}. {blocker.strip()}")
        else:
            print("No blockers saved yet. You are free")
    else:
        print("Heads up! The database file does not exist yet...")


def check_overwrite():
    if os.path.exists(FILE_NAME):
        confirm = input("Database already has data. Do you want to add more? (yes/no): ")
        if confirm.lower() != "yes":
            print("Action cancelled...")
            return False
    return True


def main():
    print("Welcome to your Team Daily Status System!")
    print("------------------------------------------")

    running = True
    while running:
        print("\n| 1. Save a new blocker | 2. Fetch all blockers | 3. Exit |")

        option = input("Choose an option: ")

        if option == "1":
            if check_overwrite():
                save_blocker()
        elif option == "2":
            fetch_blockers()
        elif option == "3":
            print("See you tomorrow!")
            running = False
        else:
            print("Invalid option. Try again!")


main()

# ENGLISH REFLECTION BLOCK

# PROTOCOL SELECTION-
# I will reach out to the team via Slack because it is a fast way to report
# an immediate blocker without interrupting anyone.
# I will send an Email to keep a record of what happened and what was fixed.
# If the bug keeps coming back, I will create a ticket in Jira to track it
# properly.

# VOCABULARY:
# This script saves daily blockers using Persistence, so the data stays even
# after closing the program. The Fetch option reads and shows all saved
# blockers. Before saving, the script warns the user to avoid an accidental
# Overwrite. If something breaks, the first step is to Reach out to the team
# on time and through the right channel.

# Author: Angela Manjarres

