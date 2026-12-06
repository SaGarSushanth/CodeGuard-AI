from backend.analyzer import analyze_code


def main():
    code = """
def add(a, b):
    result = a + b
    return result
"""

    result = analyze_code(code)
    print(result)


if __name__ == "__main__":
    main()

from backend.api import app 