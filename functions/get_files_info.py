import os
import functions.utils

def get_files_info(working_directory: str, directory: str = ".") -> str:
    result = f"Result for { f"'{directory}'" if directory != '.' else "current" } directory:\n"
    try:
        target_dir, valid_target_dir = functions.utils.is_valid_file_path(working_directory, directory)
        if not valid_target_dir:
            result += f'  Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            result += f'  Error: "{directory}" is not a directory'
        else:
            file_list = os.listdir(target_dir)
            for idx, file in enumerate(file_list):
                file_path = os.path.join(target_dir, file)
                result += f"  - {file}: file_size={os.path.getsize(file_path)}, is_dir={os.path.isdir(file_path)}"
                if idx < len(file_list) - 1:
                    result += "\n"
    except Exception as e:
        result += f"  Error: {e}"
    finally:
        return result

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}