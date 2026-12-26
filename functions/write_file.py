import os
import functions.utils

def write_file(working_directory: str, file_path: str, content: str) -> str:
    target_path, valid_target_path = functions.utils.is_valid_file_path(working_directory, file_path)
    try:
        if not valid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            parent_path = os.path.dirname(target_path)
            os.makedirs(parent_path, exist_ok=True)
            with open(target_path, "w") as file:
                file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes the specified content to a file at the given path relative to the working directory. Creates parent directories if they do not exist.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write content to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the specified file",
                },
                "required": ["file_path", "content"]
            },
        },
    },
}