class employeee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructor called    ")
def createobj():
       print("making object") 
       obj=employeee()
       print("function end")
       return obj
print("calling create obj function")
obj=createobj()
print("program end")
