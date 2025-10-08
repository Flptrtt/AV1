
from Professor import Professor
from Aluno import Aluno
from Funcionário import Funcionario


def main():
    pessoa1 = Professor("Carlos",41,"123.456.789.01","Rua Qualquer","92488-7286","Matemática")
    pessoa2 = Aluno("Maria", 16,"123.456.789.02","Rua","98888-1111","2025A01")
    pessoa3 = Funcionario("João",36,"198.765.432.10","Outra Rua","99999_0000","Bibliotecário")
    
    print(f"{pessoa1.mostrar_detalhes()}\n{pessoa2.mostrar_detalhes()}\n{pessoa3.mostrar_detalhes()}")


if __name__ == "__main__":
    main()