class itemBiblioteca:
    def _init_(self,codigo,titulo,ano):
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