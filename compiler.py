# Mini Compiler: Expression -> RISC-V Assembly
# Supports: +  -  *  /
# Example input: a = b + c * d

import re

# -------------------
# LEXER
# -------------------
def tokenize(code):
    return re.findall(r'[a-zA-Z]+|[0-9]+|[=+\-*/()]', code)

# -------------------
# AST NODE
# -------------------
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# -------------------
# PARSER
# -------------------
tokens = []
pos = 0

def parse_expression():
    node = parse_term()
    while pos < len(tokens) and tokens[pos] in ['+','-']:
        op = tokens.pop(0)
        right = parse_term()
        node = Node(op, node, right)
    return node

def parse_term():
    node = parse_factor()
    while pos < len(tokens) and tokens[0] in ['*','/']:
        op = tokens.pop(0)
        right = parse_factor()
        node = Node(op, node, right)
    return node

def parse_factor():
    tok = tokens.pop(0)
    if tok.isalpha() or tok.isdigit():
        return Node(tok)
    elif tok == '(':
        node = parse_expression()
        tokens.pop(0)
        return node

# -------------------
# CODE GENERATOR
# -------------------
reg_count = 1
assembly = []

def new_reg():
    global reg_count
    r = f"x{reg_count}"
    reg_count += 1
    return r

def generate(node):
    if node.left is None and node.right is None:
        r = new_reg()
        assembly.append(f"lw {r}, {node.value}")
        return r

    left = generate(node.left)
    right = generate(node.right)
    result = new_reg()

    if node.value == '+':
        assembly.append(f"add {result}, {left}, {right}")
    elif node.value == '-':
        assembly.append(f"sub {result}, {left}, {right}")
    elif node.value == '*':
        assembly.append(f"mul {result}, {left}, {right}")
    elif node.value == '/':
        assembly.append(f"div {result}, {left}, {right}")

    return result

# -------------------
# MAIN
# -------------------
code = input("Enter expression: ")
tokens = tokenize(code)

dest = tokens.pop(0)
tokens.pop(0)  # remove '='

tree = parse_expression()
final_reg = generate(tree)

assembly.append(f"sw {final_reg}, {dest}")

print("\nGenerated RISC-V Assembly:\n")
for line in assembly:
    print(line)
