def mostrar_menu():
    print("\n=== SISTEMA DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("0 - Sair")


def main():
    tarefas = []

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            tarefa = input("Digite a nova tarefa: ")
            tarefas.append(tarefa)
            print("Tarefa adicionada com sucesso!")

        elif opcao == "2":
            if not tarefas:
                print("Nenhuma tarefa cadastrada.")
            else:
                print("\nTarefas:")
                for i, tarefa in enumerate(tarefas, start=1):
                    print(f"{i}. {tarefa}")

        elif opcao == "3":
            numero = int(input("Digite o número da tarefa para remover: "))
            if 1 <= numero <= len(tarefas):
                removida = tarefas.pop(numero - 1)
                print(f"Tarefa '{removida}' removida.")
            else:
                print("Número inválido.")

        elif opcao == "0":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida.")


main()
