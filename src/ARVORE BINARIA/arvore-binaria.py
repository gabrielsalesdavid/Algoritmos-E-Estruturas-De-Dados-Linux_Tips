# ====================================== ARVORE BINARIA ======================================

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

raiz = No(50)
no_esquerda = No(30)
no_direita = No(70)

raiz.esquerda = no_esquerda
raiz.direita = no_direita

print(f"\nRaiz {raiz.esquerda}")
print(f"\nFilho da esquerda {raiz.esquerda.valor}")
print(f"\nFilho da direita {raiz.direita.valor}")