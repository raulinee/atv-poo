from item_biblioteca import ItemBiblioteca

class Livro(ItemBiblioteca):
    def _init_(self, codigo, titulo, ano, autor, paginas):
        super()._init_(codigo, titulo, ano)
        self.__autor = autor
        self.__paginas = paginas

    def exibir_detalhes(self):
        print(f"[Livro] (self.titulo()) - (self.__autor)")