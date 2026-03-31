#<-------student grade trackin programme-------->

 #dictionery hai jaha sara detail store hoga
student={} 
 
# user define kray k ketne student hai
n=int(input("student ke tadat kehtne hai:> "))  

# yaha per user say student ka data leya jata hai 
for i in range(n):
    print(f"\n<-----student {i+1} ka detail---->")
    print()
    name=input("NAME:> ".ljust(15))             
    rool_number=int(input("ROOL_NUMBER:> ".ljust(15)))
    field=input("FIELD:> ".ljust(15))
    total_marks=int(input("TOTAL_MARKS".ljust(15)))
    obtain_marks=int(input("OBTAIN_MARKS".ljust(15)))
    percentage=(obtain_marks/total_marks*100)

# sara detail dictionery may store keya 
    student[name]={
        "rool_no":rool_number,
        "field":field,
        "total_marks":total_marks,
        "obtain_marks":obtain_marks,
        "percentage":percentage
        }

print("data sucessfully store")    
print("<--Put the name of the student you want to search for-->")

# search section hai, name say sara detail 
search_name=input("student name:> ")
if search_name in student:
    detail=student[search_name]
    print(detail)
else:
    print("apka deya gaya name drust nhe")
        



