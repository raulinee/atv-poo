class ItemBiblioteca:
    def __init__(self, codigo, titulo, ano):
        self.__codigo = codigo
        self.__titulo = titulo
        self.__ano = ano
        self.__disponivel = True

    def codigo(self):
        return self.__codigo
    
    def titulo(self):
        return self.__titulo
    
    def ano(self):
        return self.__ano
    
    def disponivel(self):
        return self.__disponivel
    
    def emprestar(self):
        if self.__disponivel:
            self.__disponivel = False
            print(f"Item: {self.__titulo} emprestado!")
        else:
            print("Item já emprestado!")

    def devolver(self):
        if not self.__disponivel:
            self.__disponivel = True
            print(f"Item {self.__titulo} devolvido!")
        else:
            print("Item já disponivel!")
