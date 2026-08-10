class chatbot:

    def __init__(self):

        self.username = ""
        self.password = ""
        self.loggedin = False

    def manu(self):

        user_input = input("""Welcome to ChatBot ! Press keys according to you
                              1. Press 1 to signup 
                              2. Press 2 to signin
                              3. Press 3 to write the post
                              4. Press 4 to message the friend
                              5. Press any other key to Exit""")

        if user_input == "1":
            pass
        elif user_input == "2":
            pass
        elif user_input == "3":
            pass
        elif user_input == "4":
            pass
        else:
            exit()

obj = chatbot()
              