x = "global" #global scope

def outer():
    def inner():
        x = "local" #local scope
        print(x)
    inner()
outer() 

# local scope
def local_test(local_param):
    local_var = "I am local var"
    print(local_param)  # Accessible
    print(local_var)    # Accessible

local_test("I am local param")
