# ====================================== ARVORE BALANCEADA ======================================

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.altura = 1

class ArvoreAVL:
    def __init__(self):
        self.raiz = None

    def _obter_altura(self, no):
        if no is None:
            return 0
        return no.altura

    def _fator_balanceamento(self, no):
        if no is None:
            return 0
        return self._obter_altura(no.esquerda) - self._obter_altura(no.direita)

    def _atualizar_altura(self, no):
        no.altura = 1 + max(
        self._obter_altura(no.esquerda),
        self._obter_altura(no.direita)
        )

    def _rotacao_esquerda(self, no_desbalanceado):
        novo_pai = no_desbalanceado.direita
        filho_do_meio = novo_pai.esquerda

        novo_pai.esquerda = no_desbalanceado
        no_desbalanceado.direita = filho_do_meio

        self._atualizar_altura(no_desbalanceado)
        self._atualizar_altura(novo_pai)
        return novo_pai

    def _rotacao_direita(self, no_desbalanceado):
        novo_pai = no_desbalanceado.esquerda
        filho_do_meio = novo_pai.direita

        novo_pai.direita = no_desbalanceado
        no_desbalanceado.esquerda = filho_do_meio

        self._atualizar_altura(no_desbalanceado)
        self._atualizar_altura(novo_pai)

        return novo_pai

    def inserir(self, valor, mostrar_logs = True):
            self.raiz = self._inserir_no(self.raiz, valor, mostrar_logs)

    def _inserir_no(self, no_atual, valor, mostrar_logs):
        if no_atual is None:
            return No(valor)

        if valor < no_atual.valor:
            no_atual.esquerda = self._inserir_no(no_atual.esquerda, valor, mostrar_logs)
        elif  valor > no_atual.valor:
            no_atual.direita = self._inserir_no(no_atual.direita, valor, mostrar_logs)
        else:
            return no_atual

        self._atualizar_altura(no_atual)

        fator = self._fator_balanceamento(no_atual)

        if fator > 1 and valor < no_atual.esquerda.valor:
            if mostrar_logs:
                print(f"    [!] Desbalanceou no {no_atual.valor} (Esq-Esq) -> Rotação à Direita")
            return self._rotacao_direita(no_atual)

        if fator > 1 and valor > no_atual.esquerda.valor:
            if mostrar_logs:
                print(f"    [!] Desbalanceou no {no_atual.valor} (Esq-Dir) -> Rotação à Esquerda e depois à Direita")
            no_atual.esquerda = self._rotacao_esquerda(no_atual.esquerda)
            return self._rotacao_direita(no_atual)

        if fator < -1 and valor > no_atual.direita.valor:
            if mostrar_logs:
                print(f"    [!] Desbalanceou no {no_atual.valor} (Dir-Dir) -> Rotação à Esquerda!")
            return self._rotacao_esquerda(no_atual)

        if fator < -1 and valor < no_atual.direita.valor:
            if mostrar_logs:
                print(f"    [!] Desbalanceou no {no_atual.valor} (Dir-Esq) -> Rotação à Direita e depois à Esquerda")
            no_atual.direita = self._rotacao_direita(no_atual.direita)
            return self._rotacao_esquerda(no_atual)

        return no_atual

    def exibir_arvore(self, no = None, nivel = 0, prefixo = "Raiz: "):
        if nivel == 0:
            no = self.raiz
        if no is not None:
            print(" " * nivel + prefixo + f"{no.valor} (alt={no.altura})")
            if no.esquerda or no.direita:
                self.exibir_arvore(no.esquerda, nivel + 1, "Esq--> ")
                self.exibir_arvore(no.direita, nivel + 1, "Dir--> ")

if __name__ == "__main__":
    print("=== DEMO 1: O 'ESPETO' QUE NÃO ENTORTOU ===")
    arvore = ArvoreAVL()

    for numero in [10, 20, 30, 40, 50]:
        print(f"Inserindo {numero}...")
        arvore.inserir(numero)

    print("\nEstrutura final equilibrada:")
    arvore.exibir_arvore()

    print("\n=== DEMO 2: O CHOQUE DE REALIDADE (1.023 ITENS EM ORDEM) ===")
    arvore_gigante = ArvoreAVL()
    for i in range(1, 1024):
        arvore_gigante.inserir(i, mostrar_logs = False)

    print(f"Itens inseridos em ordem crescente: 1.023")
    print(f"Altura em uma Árvore Binária COMUM: 1.023 passos (o(n))")
    print(f"Altura na nossa Árvore AVL:     {arvore_gigante.raiz.altura} passos (log(n))")
