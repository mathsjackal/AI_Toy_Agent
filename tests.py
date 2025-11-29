#Tests for the main LLM project

#from functions.get_files_info import get_files_info
#from functions.get_file_content import get_file_content
#from functions.write_file import write_file
from functions.run_python_file import run_python_file


def main():
    working_dir = "calculator"
    calc_main = run_python_file(working_dir,"main.py")
    calc_8 = run_python_file(working_dir,"main.py", ["3 + 5"])
    calc_test = run_python_file(working_dir,"tests.py")
    calc_error = run_python_file(working_dir,"../main.py")
    calc_not = run_python_file(working_dir,"nonexistent.py")
    calc_not_py = run_python_file(working_dir,"lorem.txt")


    print(calc_main)
    print(calc_8)
    print(calc_test)
    print(calc_error)
    print(calc_not)
    print(calc_not_py)

    

main()