import ast


def analyze_code(code):
    try:
        tree = ast.parse(code)
        functions = []
        classes = []
        variables = []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)
            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                variables.append(node.id)

        return {
            "status": "success",
            "functions": functions,
            "classes": classes,
            "variables": sorted(set(variables)),
        }

    except SyntaxError as error:
        return {
            "status": "error",
            "message": str(error),
        }

    