import subprocess

def check_quality(file_path):
    result = subprocess.run(
        ["pylint", file_path],
        capture_output= True,
        text= True
    )

    return result.stdout