import ast


def generate_ast_simple():
    tree = ast.parse("x = 1")
    print(ast.dump(tree, indent=2))

def generate_ast_dice_roll():
    #TODO: lire le script main.py
    open()
    #TODO: résultat stocké dans une variable sous forme d'une chaine de caractère
    code_source = read...
    #TODO: parse dice_roll function
    tree = ast.parse(code_source)
    #TODO: display AST corresponding
    print(ast.dump(tree, indent=2))

if __name__ == '__main__':
    generate_ast_simple()