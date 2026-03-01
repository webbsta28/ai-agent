import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_path, directory)) 
    valid_target_dir = os.path.commonpath([working_path, target_dir]) == working_path
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
       return f'Error: "{directory}" is not a directory'
    direcotry_list = []
    try:
        for item in os.listdir(target_dir):
        
            direcotry_list.append(f"- {item}: file_size={os.path.getsize(os.path.join(target_dir, item))} bytes, is_dir={os.path.isdir(os.path.join(target_dir, item))}")
    except Exception as e:
        return f"Error: {e}"
    return "\n".join(direcotry_list)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)