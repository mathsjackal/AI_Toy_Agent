# Read the file contents within a directory:

import os
from google.genai import types


def get_file_content(working_directory, file_path):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_file_path = os.path.abspath(os.path.join(working_directory,file_path))

    if not absolute_file_path.startswith(absolute_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(absolute_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    

    MAX_CHAR = 10000 #store in a config file later
    try:

        with open(absolute_file_path, "r") as f:
            file_content_string = f.read(MAX_CHAR)
            if len(file_content_string) >= MAX_CHAR:
                file_content_string += f"[...File {file_path} truncated at 10000 characters]"
        
        return file_content_string

    except Exception as e:
        return f"Error: unable to read file {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of the given file as a string, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, relative to the working directory.",
            ),
        },
    ),
)    
