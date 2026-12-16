# MESSAGE CLASS

class Message:
    msg_count = 0

    def __init__(self, content, sender):
        self.content = content
        self.sender = sender
        Message.msg_count += 1

    @staticmethod
    def create_message(sender):
        content = input("Typing.... ")
        return Message(content, sender)

    def __str__(self):
        return f"{self.sender.user_name}: {self.content}"


# USER CLASS

class user:
    def __init__(self, user_name, user_id, password):
        self.user_name = user_name
        self.user_id = user_id
        self.password = password

    @staticmethod
    def sign_up():
        user_name = input("Enter a User Name = ")
        user_id = input("Enter a User ID = ")
        password = input("Enter a Password = ")

        account = user(user_name, user_id, password)
        return account

    def sign_in(self, password):
        if password == self.password:
            print("Logged in Successfully")
            return True
        else:
            print("Incorrect Password")
            return False

    def join_chat(self):
        print(f"{self.user_name} joined the room")

    def leave_chat(self):
        print(f"{self.user_name} left the room")

    def __str__(self):
        return self.user_name


# CHAT BOX CLASS

class Chat_box:
    def __init__(self, name):
        self.name = name
        self.user = []
        self.msg = []

    def add_user(self, account):
        if account not in self.user:
            self.user.append(account)
            account.join_chat()
        else:
            print("User already in the room")

    def remove_user(self, account):
        if account in self.user:
            self.user.remove(account)
            account.leave_chat()
        else:
            print("User not in the room")

    def send_message(self, account):
        if account in self.user:
            mess = Message.create_message(account)
            self.msg.append(mess)
        else:
            print("Join the room first")

    def show_users(self):
        print(f"\nUsers in {self.name}:")

        if not self.user:
            print("No users in the room")

        for account in self.user:
            print(account)

    def show_messages(self):
        print(f"\nChat history of {self.name}:")

        if not self.msg:
            print("No messages yet")

        for mess in self.msg:
            print(mess)

    def total_messages(self):
        print("Room messages:", len(self.msg))


# MAIN PROGRAM

room = Chat_box("General")

# Dictionary to store multiple accounts
accounts = {}

# Outer loop for Sign Up and Sign In
while True:

    print("\n===== WELCOME =====")
    print("1. Sign Up")
    print("2. Sign In")
    print("3. Show Registered Users")
    print("4. Exit")

    ch = input("Enter your choice = ")

    # SIGN UP
    if ch == "1":

        account = user.sign_up()

        if account.user_id in accounts:
            print("User ID already exists")

        else:
            accounts[account.user_id] = account
            print("Account created successfully")

    # SIGN IN
    elif ch == "2":

        uid = input("Enter your User ID = ")
        password = input("Enter your Password = ")

        if uid not in accounts:
            print("Account not found. Sign up first.")
            continue

        account = accounts[uid]

        if account.sign_in(password):

            print(f"\nWelcome, {account.user_name}!")

            # Inner loop for Chat Application
            while True:

                print("\n===== CHAT APPLICATION =====")
                print("1. Join Chat")
                print("2. Send Message")
                print("3. Show Messages")
                print("4. Show Users")
                print("5. Total Messages")
                print("6. Leave Chat")
                print("7. Logout")

                choice = input("Enter Your Choice = ")

                if choice == "1":
                    room.add_user(account)

                elif choice == "2":
                    room.send_message(account)

                elif choice == "3":
                    room.show_messages()

                elif choice == "4":
                    room.show_users()

                elif choice == "5":
                    room.total_messages()

                elif choice == "6":
                    room.remove_user(account)

                elif choice == "7":

                    if account in room.user:
                        room.remove_user(account)

                    print("Logged out successfully")
                    break

                else:
                    print("Invalid choice")

    # SHOW ALL REGISTERED USERS
    elif ch == "3":

        print("\n===== REGISTERED USERS =====")

        if not accounts:
            print("No registered users")

        for account in accounts.values():
            print(f"Name: {account.user_name}")
            print(f"User ID: {account.user_id}")
            print("--------------------")

        print("Total Users:", len(accounts))

    # EXIT APPLICATION
    elif ch == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")