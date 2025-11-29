import os
import sys  
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    verbose_flag = False    
    if len(sys.argv) < 2:
        print("Need a prompt to proceed.")
        sys.exit(1)
    else:
        prompt = sys.argv[1] 

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file content
    - Write to a file (create or update)
    - Run Python files with optional arguments

    When the user asks about code project - they are referring to the working directory. So you should start by looking at the projects files and figuring out how to run the project and how to run the tests. You'll always want to test the tests and the actual projects to verify that behavior is working.

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    
    model_name = "gemini-2.0-flash-001"
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
    )


    max_iter = 20
    for i in range(0,max_iter):





        response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=config,
        )

        if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
            verbose_flag = True

        if verbose_flag == True:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


        if response is None or response.usage_metadata is None:
            print("response is malformed")
            return

        if response.candidates:
            for candidates in response.candidates:
                if candidates is None or candidates.content is None:
                    continue
                messages.append(candidates.content)

        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_flag)
                messages.append(result)

                #print(result)
        else:
            #last text response
            print(response.text)
            return


    



main()