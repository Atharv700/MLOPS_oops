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
            self.write_post()
        elif user_input == "4":
            self.message_friend()
        else:
            exit()

    def signup(self):

        email = input("Enter your Username here ->")
        psd =   input("Enter your Password here ->")

        self.username = email
        self.password = psd

        print("*************** You have Signup Successfully ***************")
        print("\n")

        self.menu()

    def signin(self):

        if self.username == "" or self.password == "" :

            print("Please Signup first by pressing 1 in main menu")

        else:

            email = input("Enter your email here ->")
            psd = input("Enter your password here ->")

            if email == self.username and psd == self.password:

                print("*************** You had Signin Successfully ***************")
                self.loggedin = True

            else:
                print("Please Enter The correct username and password")

        print("\n")
        self.menu()

    def write_post(self):

        if self.loggedin == True:

            post = input("Write your post here ->")
            print("*************** Your post is successfully posted *************** \n",post)

        else:
            print("Please Signin first to write the post")

        print("\n")
        self.menu()

    def message_friend(self):

        if self.loggedin == False:
            print("Please Signin first then message friend and press 2")

        else :

            message = input("Enter your message here -> ")
            friend = input("Enter your Friend name here -> ")

            print(f"*************** Message : {message} is send successfully to the {friend} ***************")

        print("\n")
        self.menu()




    



obj = chatbot()
              