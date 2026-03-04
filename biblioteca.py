class Biblioteca:
    def __init__(self):
        self.__itens = []

    def adicionar_item(self,item):
        self.__itens.append(item)

    def listar_itens(self):
        for item in self.__itens:
            item.exiir_detalhes()

    def buscar_por_codigo(self, codigo):
        for item in self.__itens:
            if item.codigo() == codigo:
                return item
        return None

    def emprestar_item(self, codigo):
        item = self.buscar_por_codigo(codigo)
        if item:
            item.emprestar()
        else:
            print(f"Item com código {codigo} não encontrado.")

    def devolver_item(self, codigo):
        item = self.buscar_por_codigo(codigo)
        if item:
            item.devolver()
        else:
            print(f"Item com código {codigo} não encontrado.")
        for item in self.__itens:
            item.exibir.detalhes()