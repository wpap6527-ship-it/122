class  IOSstring :
    def __init__(self):
          self.str1=  ""

    def get_string(self):
         self.str1=input("enter a string")

    def print_string(self):
         print("result is " , self.str1.upper() )
ob=IOSstring()
ob.get_string()
ob.print_string()

ob1=IOSstring()
ob1.get_string()
ob1.print_string()
