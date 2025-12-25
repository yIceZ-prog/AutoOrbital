import tkinter as tk
from tkinter import messagebox

from utils import formatar_cpf
from scheduler import MealScheduler
from database import save_credentials


def iniciar_interface():
    root = tk.Tk()
    root.title("Agendamento de Refeições - IFFar")
    root.geometry("400x220")

    tk.Label(root, text="Preencha os dados para continuar").pack(pady=10)

    tk.Label(root, text="CPF").pack()
    cpf_entry = tk.Entry(root, width=30)
    cpf_entry.pack()

    tk.Label(root, text="Senha").pack()
    senha_entry = tk.Entry(root, show="*", width=30)
    senha_entry.pack()

    def iniciar():
        cpf = formatar_cpf(cpf_entry.get())
        senha = senha_entry.get().strip()

        if not cpf or not senha:
            messagebox.showerror(
                "Erro",
                "Preencha todos os campos corretamente."
            )
            return

        salvar = messagebox.askyesno(
            "Salvar dados",
            "Deseja salvar essas informações para não precisar digitá-las novamente?"
        )

        if salvar:
            save_credentials(cpf, senha)

        root.destroy()

        scheduler = MealScheduler(cpf, senha)
        if scheduler.configurar_dias_agendamento():
            scheduler.executar_agendamentos()


    tk.Button(root, text="Iniciar", command=iniciar).pack(pady=15)
    root.mainloop()