from typing import Callable


def run_menu(
    on_calculate_hours: Callable[[], None],
    on_fetch_today_hours: Callable[[], None],
    on_suggest_exit_time: Callable[[], None],
) -> None:
    while True:
        print("\n===============================================")
        print("         SISTEMA DE CONTROLE DE PONTO         ")
        print("===============================================\n")

        print("  1. Calcular horas trabalhadas")
        print("  2. Buscar horas trabalhadas automaticamente")
        print("  3. Sugerir horário de saída")
        print("")
        print("  9. AJuda")
        print("  0. Sair\n")

        print("-----------------------------------------------")
        choice = input("Escolha uma opção: ").strip()
        print("")

        if choice == "1":
            on_calculate_hours()
        elif choice == "2":
            on_fetch_today_hours()
        elif choice == "3":
            on_suggest_exit_time()
        elif choice == "9":
            print("Ajuda: Escolha uma opção do menu digitando o número correspondente.")
        elif choice == "0":
            print("Encerrando o programa. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
