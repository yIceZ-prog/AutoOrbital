from tkinter import Tk, messagebox

from gui import iniciar_interface
from scheduler import MealScheduler
from database import (
    criar_tabela,
    obter_dados,
    deletar_dados
)


def main():
    criar_tabela()

    dados = obter_dados()

    if dados:
        cpf, senha = dados

        root = Tk()
        root.withdraw()

        continuar = messagebox.askyesno(
            "Dados encontrados",
            "Foram encontrados dados armazenados.\n\n"
            "Clique em:\n"
            "• SIM → continuar usando os dados salvos\n"
            "• NÃO → deletar os dados e inserir novamente"
        )

        root.destroy()

        if continuar:
            scheduler = MealScheduler(cpf, senha)
            if scheduler.configurar_dias_agendamento():
                scheduler.executar_agendamentos()
        else:
            deletar_dados()
            iniciar_interface()

    else:
        iniciar_interface()


if __name__ == "__main__":
    main()