from functions.get_file_content import get_file_content
import os


#result = get_file_content("calculator", "lorem.txt")

#print("Returned Text Size: ", len(result))
#print(result[-100:])

def print_file(file_name, file_content):
    print("--------------------------------------------------------")
    print(file_name)
    print(file_content)
    print("--------------------------------------------------------")

test_list = [("main.py",get_file_content("calculator", "main.py")), 
             ("pkg/calculator.py", get_file_content("calculator", "pkg/calculator.py")), 
             ("/bin/cat", get_file_content("calculator", "/bin/cat")), 
             ("pkg/does_not_exist.py", get_file_content("calculator", "pkg/does_not_exist.py"))
]

for file_name,file_content in test_list:
    print_file(file_name, file_content)