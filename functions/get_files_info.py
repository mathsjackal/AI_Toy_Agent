import os

#- README.md: file_size=1032 bytes, is_dir=False
#- src: file_size=128 bytes, is_dir=True
#- package.json: file_size=1234 bytes, is_dir=False
from google.genai import types


def get_files_info(working_directory, directory="."):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_directory = ""
    
    absolute_directory = os.path.abspath(os.path.join(working_directory,directory))

    if not absolute_directory.startswith(absolute_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    total_response = ""

    contents = os.listdir(absolute_directory)
    for content in contents:
        content_path = os.path.join(absolute_directory,content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        total_response += f"- {content}: file_size={size} bytes, is_dir={is_dir}\n"
    return total_response
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)    




