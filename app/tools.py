import math
from ddgs import DDGS


def calculator(expression: str):
    """Perform mathematical calculations."""

    allowed_names = {
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log,
        "pi": math.pi,
        "e": math.e
    }

    import ast

    def calculate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.Name) and node.id in allowed_names:
            value = allowed_names[node.id]
            if isinstance(value, (int, float)):
                return value
            raise ValueError("Function must be called.")

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Unsupported function.")

            function = allowed_names.get(node.func.id)

            if not callable(function):
                raise ValueError("Unsupported function.")

            if node.keywords:
                raise ValueError("Keyword arguments are not supported.")

            return function(*(calculate(arg) for arg in node.args))

        if isinstance(node, ast.BinOp):
            left = calculate(node.left)
            right = calculate(node.right)

            operations = {
                ast.Add: lambda: left + right,
                ast.Sub: lambda: left - right,
                ast.Mult: lambda: left * right,
                ast.Div: lambda: left / right,
                ast.Pow: lambda: left ** right,
                ast.Mod: lambda: left % right
            }

            operation = operations.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            return operation()

        if isinstance(node, ast.UnaryOp):
            value = calculate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            if isinstance(node.op, ast.UAdd):
                return value

        raise ValueError("Invalid mathematical expression.")

    tree = ast.parse(expression, mode="eval")
    return calculate(tree.body)


def search_tool(query: str):
    """Search the internet for relevant information."""

    results = DDGS().text(query, max_results=5)

    if not results:
        raise ValueError("No search results found.")

    return "\n".join(
        f"Title: {item.get('title')}\n"
        f"Description: {item.get('body')}"
        for item in results
    )
