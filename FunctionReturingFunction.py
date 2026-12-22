def Outer():
    def Inner():
        print("Inside Inner")

    return Inner

result = Outer()
result()