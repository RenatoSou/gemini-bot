from functions.get_files_info import get_files_info
import os

def print_results(working_directory, directory):
  
    result = get_files_info(working_directory, directory)

    print("Result for current directory") if directory=="." else print(f"Result for {directory} directory")

    print(result)


print_results("calculator", ".")
print_results("calculator", "pkg")
print_results("calculator", "/bin")
print_results("calculator", "../")   


