class Biblioteca:
    def __init__(self):
        self.__itens = []

    def adicionar_item(self,item):
        self.__itens.append(item)

    def listar_itens(self):
        for item in self.__itens:
            item.exiir.detalhes()