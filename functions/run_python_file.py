import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file and executes its code",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to find a file and run it",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Argument"
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        # absolute path in where we are going to work
        working_dir_abs = os.path.abspath(working_directory)
        # absolute path for the file that we will work with
        file_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

        # check if mellow doen'st leave working premises
        if not file_path_abs.startswith(working_dir_abs + os.sep):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        # chaeck if file exists
        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        # check if it's not python file cause it should be
        if not file_path_abs.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        
        # call subprocess
        command = ["python", file_path_abs]
        # check if there are more args provided
        if args != None:
            command.extend(args)

        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        output = ""
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}\n"
        if not result.stdout and not result.stderr:
            output += "No output produced"
        if result.stdout:
            output += f"STDOUT:\n{result.stdout}"
        if result.stderr:
            output += f"STDERR:\n{result.stderr}"
        return output
    
    except Exception as e:
        return f"Error: {str(e)}"