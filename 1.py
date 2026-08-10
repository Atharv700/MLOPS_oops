class employee:

    def __init__(self):

        self.name = "Atharv"
        self.id= 123
        self.sallary = 20000

    def work(self, department):
        print(f"{self.name} is working in the {department}")

obj1 = employee()

# print(obj1.id)
# department = input("tpe your deparetment")
# obj1.work(department)

ls = [1,2,4]
str = "hello"
num = 10
print(type(obj1))

print(type(ls))
print(type(str))
print(type(num))    

ls.