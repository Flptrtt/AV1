class Pizza:
    # Atributos da classe (Construtor padrão)
    def __init__(self, sabor, tamanho, preco):
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco = preco

    # Método nosso criado para descrever
    def descricao(self):
        return f"Pizza {self.tamanho} de {self.sabor} por R${self.preco:.2f} "

#Instanciando objetos da classe Pizza
pizza1 = Pizza("Calabresa", "Família", 62.90)
pizza2 = Pizza("Mussarela", "Média", 49.90)

print(pizza1.descricao())
print(pizza2.descricao())
