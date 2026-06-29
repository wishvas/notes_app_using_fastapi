# type checking ... firstname can be list or string ... not necessary as python is type free

def add(firstname : str | list[str, str, str] , lastname : str | list =None) :
        # firstname= firstname.capitalize()
         return str(firstname)+" "+lastname

f=["hello","hi","how"]
l="musk"

name = add(f, l)
print(name)
