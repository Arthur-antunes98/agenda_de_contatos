from contatos import *

def menu():
    while True:
        print("\n AGENDA DE CONTATOS")
        print("1. Adicionar contato")
        print("2. Listar Contatos")
        print("3. Editar contato")
        print("4. Marcar/desmarcar favorito")
        print("5. Listar Favoritos")
        print("6. Apagar contato")
        print("0. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            adicionar_contato(nome, telefone, email)
        
        elif opcao == "2":
            listar_contatos()

        elif opcao == "3":
            listar_contatos()
            try:
                indice = int(input("Número do contato que deseja editar: ")) -1
                nome = input("Novo nome: ")
                telefone = input("Novo telefone: ")
                email = input("Novo Email: ")
                editar_contato(indice, nome, telefone, email)
            except ValueError:
                print("Entrada inválida.")
        
        elif opcao == "4":
            listar_contatos()
            try:
                indice = int(input("Número de contato que deseja marcar/desmarcar: ")) -1
                marcar_favorito(indice)
            except ValueError:
                print("Entrada inválida.")

        elif opcao == "5":
            listar_favoritos()

        elif opcao == "6":
            listar_contatos()
            try:
                indice = int(input("Número do contato que deseja apagar: ")) -1
                apagar_contato(indice)
            except ValueError:
                print("Entrava inválida.")

        elif opcao == "0":
            print("\n Saindo da agenda. Até logo!")
            break
        else:
            print("\n Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu()
