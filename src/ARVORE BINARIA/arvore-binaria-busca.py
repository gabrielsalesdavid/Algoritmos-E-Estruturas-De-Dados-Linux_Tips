# ====================================== ARVORE BINARIA BUSCA ======================================

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

class ArvoreBinaria:
    def __init__(self):
        self.raiz = None

    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir_no(self.raiz, valor)

    def _inserir_no(self,no_atual, valor):
            if valor < no_atual.valor:
                if no_atual.esquerda is None:
                    no_atual.esquerda = No(valor)
                else:
                    self._inserir_no(no_atual.esquerda, valor)

            elif valor > no_atual.valor:
                if no_atual.direita is None:
                    no_atual.direita = No(valor)
                else:
                    self._inserir_no(no_atual.direita, valor)

    def buscar(self, valor):
        return self._buscar_no(self.raiz, valor)

    def _buscar_no(self, no_atual, valor):
        if no_atual is None:
            print(f"    -> Chegou no vazio. {valor} não existe na árvore.")
            return False
        
        print(f"    -> Visitando o nó {no_atual.valor}...")

        if valor == no_atual.valor:
            print(f"    -> ENCONTRADO!")
            return True

        if valor < no_atual.valor:
            return self._buscar_no(no_atual.esquerda, valor)

        return self._buscar_no(no_atual.direita, valor)

    def exibir_em_ordem(self):
        resultado = []
        self._percorrer_em_ordem(self.raiz, resultado)
        return resultado

    def _percorrer_em_ordem(self, no_atual, resultado):
        if no_atual is not None:
            self._percorrer_em_ordem(no_atual.esquerda, resultado)
            resultado.append(no_atual.valor)
            self._percorrer_em_ordem(no_atual.direita, resultado)

if __name__ == "__main__":
    arvore = ArvoreBinaria()

    numeros = [50, 30, 70, 20, 40, 60, 80]
    print(f"Inserindo na ordem de chegada: {numeros}")

    for numero in numeros:
        arvore.inserir(numero)

    print("\n--- TESTE DE BUSCA (Alvo: 40) ---")
    arvore.buscar(40)
    print("\n--- TESTE DE BUSCA (Alvo: 99) ---")
    arvore.buscar(99)
    print("\n--- LEITURA EM ORDEM (Sem usar .sort()) ---")
    print(f"\nValores ordenados: {arvore.exibir_em_ordem()}")