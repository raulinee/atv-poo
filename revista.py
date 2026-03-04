from item_biblioteca import ItemBiblioteca

class Revista(ItemBiblioteca):
    def _init_(self, codigo, titulo, ano, edicao, mes):
        super()._init_(codigo, titulo, ano)
        self.__edicao = edicao
        self.__mes = mes
    
    def exibir_detalhes(self):
        print(f"[Revista] {self.titulo} - {self.__mes}")