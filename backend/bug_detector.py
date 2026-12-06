import ast


def detect_bugs(code):
    issues = []

    try:
        tree = ast.parse(code)
    except SyntaxError as error:
        return [f"Syntax error: {error}"]

    for node in ast.walk(tree):
        if (
            isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Div)
            and isinstance(node.right, ast.Constant)
            and node.right.value == 0
        ):
            issues.append(f"Division by zero at line {node.lineno}")
        elif (
            isinstance(node, ast.Compare)
            and isinstance(node.left, ast.Constant)
        ):
            issues.append(f"Review comparison at line {node.lineno}")

    return issues