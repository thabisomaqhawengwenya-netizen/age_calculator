print ("hello")
name = input("what is your name?")

birthyear = int(input("What year were you born?"))
currentyear =2026
 
age = int(currentyear) - int(birthyear)
 
def calc():
    ans =int(currentyear - birthyear)
    print(f"{name} you are",ans, "year old")
calc()