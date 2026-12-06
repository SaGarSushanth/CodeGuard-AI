from backend.analyzer import analyze_code

def test_function_detection():
    code = "def hello(): return 'Hi'"
    result = analyze_code(code)

    assert result["status"]  == "success"
    assert "hello" in result["functions"]


def test_invalid_code():

    code = "def hello("

    result = analyze_code(code)

    assert result["status"] == "error"