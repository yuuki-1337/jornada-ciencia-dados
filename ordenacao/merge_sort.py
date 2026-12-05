import random

def merge(L, inicio, meio, fim):
    L_esq = L[inicio:meio]
    L_dir = L[meio:fim]
    i, j = 0, 0
    for k in range(inicio, fim):
        if i >= len(L_esq):
            L[k] = L_dir[j]
            j += 1
        elif j >= len(L_dir):
            L[k] = L_esq[i]
            i += 1
        elif L_esq[i] < L_dir[j]:
            L[k] = L_esq[i]
            i += 1
        else:
            L[k] = L_dir[j]
            j += 1
    


def merge_sort(L, inicio=0, fim=None):
    if fim is None:
        fim = len(L)
    if (fim-inicio > 1):
        meio = (inicio + fim) // 2
        merge_sort(L, inicio, meio)
        merge_sort(L, meio, fim)
        merge(L, inicio, meio, fim)

def main():
    lista = [10, 20, 1, 5, 2, 7, 4, 37, 46, 3, 9]
    print("LISTA CRIADA", "-"*10)
    print(lista)
    merge_sort(lista)
    print()
    print("LISTA ORDENADA", "-"*10)
    print(lista)
    

if __name__ == '__main__':
    main()
