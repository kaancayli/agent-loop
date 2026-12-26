import os
import functions.utils
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    target_path, valid_target_path = functions.utils.is_valid_file_path(working_directory, file_path)
    try:
        if not valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            with open(target_path, "r") as file:
                content = file.read(10_000)
                if file.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Retrieves the content of the specified file relative to the working directory. Provides the first 10_000 chars.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to file to list contents of, relative to the working directory (default is the working directory itself)",
                },
                "required": ["file_path"]
            },
        },
    },
}
