import tkinter as tk
from tkinter import simpledialog, messagebox
from datetime import datetime, timedelta
import logging


def ask_schedule_days():
    def perguntar_dias():
        root = tk.Tk()
        root.withdraw()
        entrada = simpledialog.askstring(
            "Configuração",
            "Digite os dias do mês para agendar o almoço (ex: 12,15,20)\n"
            "Ou digite 'auto' para segunda a sexta:"
        )
        root.destroy()
        return entrada

    entrada = perguntar_dias()
    if entrada is None:
        return None

    agora = datetime.now()
    hoje = agora.date()
    hora_atual = agora.time()

    if entrada.lower() == 'auto':
        dias_semana = []
        for i in range(7):
            dia = hoje + timedelta(days=i)
            if dia.weekday() < 5:
                dias_semana.append(dia.day)

        logging.info(f"Dias configurados automaticamente: {dias_semana}")
        return dias_semana

    else:
        try:
            dias = [int(dia.strip()) for dia in entrada.split(',')]

            # 🔴 REGRA DAS 17:00
            amanha = hoje + timedelta(days=1)

            for dia in dias:
                if dia == amanha.day and hora_atual >= agora.replace(
                    hour=17, minute=0, second=0, microsecond=0
                ).time():
                    logging.error(
                        "Tentativa de agendamento para o próximo dia após 17:00."
                    )
                    messagebox.showerror(
                        "Erro de horário",
                        "Não é possível agendar para o próximo dia após as 17:00."
                    )
                    return None

            logging.info(f"Dias configurados manualmente: {dias}")
            return dias

        except ValueError:
            logging.error("Formato inválido.")
            messagebox.showerror(
                "Erro",
                "Formato inválido. Use números separados por vírgula."
            )
            return None