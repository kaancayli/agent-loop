import os
from functools import lru_cache

def is_valid_file_path(working_directory: str, file_path: str) -> tuple[str, bool]:
        workdir_absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(workdir_absolute_path, file_path))

        # Will be True or False
        return target_dir, os.path.commonpath([workdir_absolute_path, target_dir]) == workdir_absolute_path