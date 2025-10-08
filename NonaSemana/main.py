from PizzaPadrao import PizzaPadrao
from PizzaDoce import PizzaDoce

def main():
    pizza_calabresa = PizzaPadrao("Calabresa", "Pequena",50.00,"Tomate, oregano")
    pizza_marguerita = PizzaPadrao("Marguerita", "Média",55.00,"Tomate, oregano, queijo")
    pizza_comum = PizzaPadrao("Calabresa","Família",29.95,"Tomate, cebola")
    pizza_chocolate = PizzaDoce("Chocolate com Morango","Pequena",31.90,"Chocolate, Morango","Chocolate")
   
    pizza_comum.mostrar_detalhes()
    pizza_chocolate.mostrar_detalhes()
    pizza_calabresa.mostrar_detalhes()
    pizza_marguerita.mostrar_detalhes()
    
if __name__ == "__main__":
    main()