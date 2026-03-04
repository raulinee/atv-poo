from item_biblioteca import ItemBiblioteca

class Livro(ItemBiblioteca):
    def __init__(self, codigo, titulo, ano, autor, paginas):
        super().__init__(codigo, titulo, ano)
        self.__autor = autor
        self.__paginas = paginas

    def exibir_detalhes(self):
        print("=== Livro ===")
        print(f"Código: {self.codigo()}")
        print(f"Título: {self.titulo()}")
        print(f"Ano: {self.ano()}")
        print(f"Autor: {self.__autor}")
        print(f"Páginas: {self.__paginas}")
        print(f"Disponível: {self.disponivel()}")