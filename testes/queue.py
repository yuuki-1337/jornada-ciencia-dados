from estrutura_dados.lista_encadeada.node import Node

class Queue:
    def __init__(self):
        self.first = None
        self.last = None
        self._size = 0

    def push(self, elem):
        node = Node(elem)
        if self.last is None:
            self.last = node

        else:
            self.last.next = node
            self.last = node

        if self.first is None:
            self.first = node

        self._size += 1

    def pop(self):
        if self._size > 0:
            elem = self.first.data
            self.first = self.first.next
            self._size -= 1
            return elem

        raise IndexError("The queue is empty")

    def __len__(self):
        return self._size

    def __repr__(self):
        if self._size > 0:
            r = ""
            pointer = self.first
            while pointer:
                r += str(pointer.data) + " "
                pointer = pointer.next
            return r

    def __str__(self):
        return self.__repr__()

def main():
    queue = Queue()
    queue.push(8)
    queue.push(10)
    print(queue)
    queue.pop()
    print(queue)

if __name__ == '__main__':
    main()
        