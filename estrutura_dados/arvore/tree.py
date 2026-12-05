from estrutura_dados.lista_encadeada.node import Node

class BinaryTree:
    def __init__(self, data=None):
        if data:
            node = Node(data)
            self.root = node

        else:
            self.root = None

    def simetric_traversal(self, node=None):
        if node is None:
            node = self.root

        if node.left:
            print('(', end='')
            self.simetric_traversal(node.left)

        print(node, end="")

        if node.right:
            self.simetric_traversal(node.right)
            print(')', end='')
