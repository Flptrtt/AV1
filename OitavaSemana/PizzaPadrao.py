class PizzaPadrao:
    def __init__(self,sabor,tamanho,preco,ingredientes):
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco = preco
        self.ingredientes = ingredientes

    def mostrar_detalhes(self):
        print(f''' 
            --- Detalhes da Pizza ---
                Tamanho: {self.tamanho}
                Sabor: {self.sabor}
                Ingredientes: {self.ingredientes}
                Preço: R${self.preco:.2f}''')

# pizza_calabresa = PizzaPadrao("Calabresa", "Pequena",50.00,"Tomate, oregano")
# pizza_marguerita = PizzaPadrao("Marguerita", "Média",55.00,"Tomate, oregano, queijo")

# pizza_calabresa.mostrar_detalhes()
# pizza_marguerita.mostrar_detalhes()