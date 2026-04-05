import os
import subprocess
from google import genai
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir

        if valid_target_dir is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        os.makedirs(os.path.dirname(target_dir), exist_ok = True)
    
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]

        if args != None:
            command.extend(args)

        process = subprocess.run(command, capture_output = True, text = True, timeout = 30 )

        output = ''
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"

        if process.stdout is None and process.stderr is None:
            output += "No output produced\n"

        else: 
            if process.stdout != "":
                output += f"STDOUT: {process.stdout}" 
            if process.stderr != "":
                output += f"STDERR: {process.stderr}" 

        return output
    except Exception as e:
        print(f"Error executing Python file: {e}")


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python file with optional args",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to Python file, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type = types.Type.ARRAY,
                description="List of optional arguments",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Command-line argument"
                )
            )
        },
        required=["file_path"]
    )
)