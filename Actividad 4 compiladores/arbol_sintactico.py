import re

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def tokenize(expr):
    tokens = re.findall(r'\d+|[a-zA-Z_]\w*|[()+\-*/=]', expr)
    return tokens

def parse_expression(tokens):
    node, tokens = parse_term(tokens)
    while tokens and tokens[0] in ('+', '-'):
        op = tokens.pop(0)
        right, tokens = parse_term(tokens)
        node = Node(op, node, right)
    return node, tokens

def parse_term(tokens):
    node, tokens = parse_factor(tokens)
    while tokens and tokens[0] in ('*', '/'):
        op = tokens.pop(0)
        right, tokens = parse_factor(tokens)
        node = Node(op, node, right)
    return node, tokens

def parse_factor(tokens):
    if tokens[0] == '(':
        tokens.pop(0)
        node, tokens = parse_expression(tokens)
        if not tokens or tokens[0] != ')':
            raise ValueError("Falta un paréntesis de cierre ')'")
        tokens.pop(0)  # Remove ')'
        return node, tokens
    elif re.match(r'[a-zA-Z_]\w*|\d+', tokens[0]):
        node = Node(tokens.pop(0))
        return node, tokens
    else:
        raise ValueError("Token inesperado: " + tokens[0])

def parse_assignment(tokens):
    if len(tokens) >= 3 and tokens[1] == '=':
        left = Node(tokens.pop(0))
        tokens.pop(0)  # Remove '='
        right, tokens = parse_expression(tokens)
        if tokens:  # Should be empty if the expression is valid
            raise ValueError("Tokens no consumidos: " + str(tokens))
        return Node('=', left, right)
    else:
        node, tokens = parse_expression(tokens)
        if tokens:
            raise ValueError("Tokens no consumidos: " + str(tokens))
        return node

def print_tree(node, indent=""):
    if node is not None:
        print(indent + str(node.value))
        if node.left or node.right:
            print_tree(node.left, indent + "  ")
            print_tree(node.right, indent + "  ")

if __name__ == "__main__":
    while True:
        expr = input("Ingresa la expresión (o escribe 'salir' para terminar): ")
        if expr.strip().lower() == 'salir':
            break
        try:
            tokens = tokenize(expr)
            tree = parse_assignment(tokens)
            print("Árbol sintáctico:")
            print_tree(tree)
        except Exception as e:
            print("Error:", e)