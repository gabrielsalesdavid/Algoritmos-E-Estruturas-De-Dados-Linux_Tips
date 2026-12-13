# ====================================== INVERTER ARVORE BINARIA ======================================

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

def inverter_arvore(no):
    if no is None:
        return None

    no.esquerda, no.direita = no.direita, no.esquerda

    inverter_arvore(no.esquerda)
    inverter_arvore(no.direita)

    return no

def exibir_arvore(no, nivel = 0, prefixo = "Raiz: "):
    if no is not None:
        print("     " * nivel + prefixo + str(no.valor))
        if no.esquerda or no.direita:
            exibir_arvore(no.esquerda, nivel + 1, "Esq--> ")
            exibir_arvore(no.direita, nivel + 1, "Dir--> ")

if __name__ == "__main__":
    raiz = No(4)
    raiz.esquerda = No(2)
    raiz.direita = No(7)

    raiz.esquerda.esquerda = No(1)
    raiz.esquerda.direita = No(3)
    raiz.direita.esquerda = No(6)
    raiz.direita.direita = No(9)

    print("=== ÁRVORE ORIGINAL ===")
    exibir_arvore(raiz)

    inverter_arvore(raiz)

    print("\n=== ÁRVORE INVERTIDA (ESPELHADA) ===")
    exibir_arvore(raiz)