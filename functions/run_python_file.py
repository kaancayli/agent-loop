import os
import functions.utils
from config import FILE_EXTENSION
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    target_path, valid_target_path = functions.utils.is_valid_file_path(working_directory, file_path)
    try:
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path.split(".")[-1] != FILE_EXTENSION:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args and len(args):
            command.extend(args)
        proc = subprocess.run(command, cwd=os.path.abspath(working_directory), timeout=30, capture_output=True, text=True)
        output = ""
        if proc.returncode > 0:
            output += f"Process exited with code {proc.returncode}"
        if len(proc.stderr) == 0 and len(proc.stdout) == 0:
            output += f"\nNo output produced"
            return output
        if len(proc.stdout):
            output += f"\nSTDOUT: {proc.stdout}"
        if len(proc.stderr):
            output += f"\nSTDERR: {proc.stderr}"
        
        return output
            
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file at the specified path relative to the working directory  and returns its output. Optional arguments can be passed to the script.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Optional list of arguments to pass to the Python script",
                    "items": { "type": "string" }
                },
                "required": ["file_path"]
            },
        },
    },
}