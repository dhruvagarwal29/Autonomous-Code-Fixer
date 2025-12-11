import os
import subprocess
from google.genai import types


def run_python_file(working_directory: str, file_path: str, input_args=[]):
    working_directory_abspath = os.path.abspath(working_directory)
    file_path_abspath = os.path.abspath(os.path.join(working_directory, file_path))

    if not file_path_abspath.startswith(working_directory_abspath):
        return f'Error: "{file_path}" is not in the working directory'

    if not os.path.isfile(file_path_abspath):
        return f"Error: {file_path} is not a file"

    if not file_path.endswith(".py"):
        return f"Error: {file_path} is not a Python file"

    try:
        final_args = ["python3", file_path]
        final_args.extend(input_args)
        output = subprocess.run(
            args=final_args,
            timeout=30,
            capture_output=True,
            cwd=working_directory_abspath,
        )
        stdout_str = output.stdout.decode("utf-8")
        stderr_str = output.stderr.decode("utf-8")

        final_string = f"""
        STDOUT:\n{stdout_str}
        STDERR:\n{stderr_str}
        """

        if output.stdout == "" and output.stderr == "":
            final_string = "No output produced!\n"

        if output.returncode != 0:
            final_string += f"Process exited with code {output.returncode}"

        return final_string
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file and returns a multi-line string with structured "
    "'STDOUT', 'STDERR', and 'Process exited with code <N>' sections for clear parsing.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory.",
            ),
            "input_args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings to be used as the CLI args for the Python file.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)
