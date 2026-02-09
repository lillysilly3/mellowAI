import os

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        # is it a valid directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        # iterating through items in target_dir to gather info
        result = ""
        items = os.listdir(target_dir)
        for item in items:
            full_path = os.path.join(target_dir, item)
            result += f"- {item}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}\n"
        return result
    except Exception as e:
        return f"Error: {str(e)}"

   