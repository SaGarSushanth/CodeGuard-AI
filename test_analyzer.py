from analyzer import analyze_code

sample_code = """
import subprocess

def greet():
    message = "Hello"

class Student:
    pass

subprocess.call("echo hello", shell=True)
"""
result = analyze_code(sample_code)

print("CODE ANALYSIS RESULT")
print("--------------------")

for key, value in result.items():
    print(f"{key}: {value}")
