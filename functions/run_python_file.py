import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    working_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_path, file_path)) 
    valid_target_dir = os.path.commonpath([working_path, target_dir]) == working_path
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_dir):
       return f'Error: "{file_path}" does not exist or is not a regular file'
    if not target_dir.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file' 
    try:
        command = ["python", target_dir]
        if args != None:
            command.extend(args)
        complete_process = subprocess.run(command, cwd=working_path, text=True, capture_output=True, timeout=30)
        exit_list = []
        if complete_process.returncode != 0:
            exit_list.append(f"Process exited with code {complete_process.returncode}")
        if complete_process.stdout == "" and complete_process.stderr == "":
            exit_list.append("No output produced")
        else:
            if complete_process.stdout:
                exit_list.append(f"STDOUT:\n{complete_process.stdout}")

            if complete_process.stderr:
                exit_list.append(f"STDERR:\n{complete_process.stderr}")

        exit_string ="\n".join(exit_list)
        return exit_string
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="a function that will run a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="a path to the file you want to run",
            ),
            "args": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(type=types.Type.STRING, description="additional modifiers"),
            )
        },
        required=["file_path"]
    ),
)