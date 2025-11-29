# This is the dangerous one:

import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    pass
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_file_path = os.path.abspath(os.path.join(working_directory,file_path))

    if not absolute_file_path.startswith(absolute_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'


    if not os.path.isfile(absolute_file_path):
        return f'Error: File "{file_path}" not found.'

    if not absolute_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    #
    
    try:
        main_args = ["python3", file_path]
        main_args.extend(args)
        output = subprocess.run(main_args, cwd = absolute_working_directory ,timeout = 30, capture_output=True)


        final_string = f""""
        STDOUT:{output.stdout}
        STDERR:{output.stderr}
        """
        if output.returncode != 0:
            final_string += f"Process exited with code {output.returncode}"
        
        if output.stdout == "" and output.stderr == "":
            final_string = "No output produced"

        return final_string        
    except Exception as e:
        return f"Unable to execute python file {file_path} = {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file using the python 3 interpreter and can use optional arguments as an array, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory.",
            ),
           "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings to be used as the CLI args for the python.",
                items=types.Schema(
                    type=types.Type.STRING
                )
            ),
        },
    ),
)    