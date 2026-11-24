import ast


def generate_ast_simple():
    tree = ast.parse("x = 1")
    print(ast.dump(tree, indent=2))

def generate_ast_dice_roll():
    #TODO: parse dice_roll function and display AST
    pass

if __name__ == '__main__':
    generate_ast_simple()