class StringVar:
    def __init__(self, initial_value=""):
        self.value=str(initial_value)
    def set(self, new_value):
        self.value=str(new_value)
    def get(self):
        return self.value


if __name__=="__main__":
    my_string=StringVar("Привет")
    print({my_string.get()})
    my_string.set("Hello")
    print({my_string.get()})
   
