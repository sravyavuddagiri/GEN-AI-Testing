"""age=int(input("enter age :"))
print("Student age is :",age)

#ssample data
#TC1:20,TC2:Ten

try:
    age=int(input("enter age :"))
    print("Student age is :",age)
except:
    print("something went wrong")
finally:
    print("I'll always do my job!")


try:
    a=int(input("enter number 1 :"))
    b=int(input("enter number 2 :"))
    c=a/b
    print("result :",c)
except:
    print("something went wrong")
finally:
    print("I'll always do my job!")"""

try:
    a=int(input("enter number 1 :"))
    b=int(input("enter number 2 :"))
    c=a/b
except ValueError as e:
    print("invalid value",e)
except ZeroDivisionError as e:
    print("division is not possible",e)
else:
    print("result :",c)