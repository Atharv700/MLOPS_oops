class chatbot:

    def __init__(self):

        self.username = ""
        self.password = ""
        self.loggedin = False
        self.menu()

    def menu(self):

        user_input = input("""Welcome to ChatBot ! Press keys according to you
                              1. Press 1 to signup 
                              2. Press 2 to signin
                              3. Press 3 to write the post
                              4. Press 4 to message the friend
                              5. Press any other key to Exit ->  """)

        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            pass
        elif user_input == "4":
            pass
        else:
            exit()

    def signup(self):

        email = input("Enter your Username here ->")
        psd =   input("Enter your Password here ->")

        self.username = email
        self.password = psd

        print("You have Signup Successfully")
        print("\n")

        self.menu()

    def signin(self):

        if self.username == "" or self.password == "" :

            print("Please Signup first by pressing 1 in main menu")

        else:

            email = input("Enter your email here ->")
            psd = input("Enter your password here ->")

            if email == self.username and psd == self.password:

                print("You had Signin Successfully ")
                self.loggedin = True

            else:
                print("Please Enter The correct username and password")

        print("\n")
        self.menu()



obj = chatbot()
              