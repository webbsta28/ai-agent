import os
from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):
    working_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_path, file_path)) 
    valid_target_file = os.path.commonpath([working_path, target_file]) == working_path
    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
       return f'Error: File not found or is not a regular file: "{file_path}"'
    MAX_CHARS = 10000
    content = ""
    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_content_string}" truncated at {MAX_CHARS} characters]'
                return content
            content += f'{file_content_string}'
            return content
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="returns the contents of a file as a string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="a path to the file you want to read",
            ),
        },
        required=["file_path"],
    ),
)