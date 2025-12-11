import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    working_directory_abspath = os.path.abspath(working_directory)
    directory_abspath = os.path.abspath(os.path.join(working_directory, directory))

    if not directory_abspath.startswith(working_directory_abspath):
        return f'Error: "{directory}" is not in the working directory'

    final_response = ""
    contents = os.listdir(directory_abspath)

    for content in contents:
        content_path = os.path.join(directory_abspath, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        final_response += f"- {content}: file_size={size} bytes, is_dir={is_dir}\n"

    return final_response


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
