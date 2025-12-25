import time
import logging
from selenium import webdriver

from auth import AuthHandler
from navigation import NavigationHandler
from booking import BookingHandler
from days_dialog import ask_schedule_days


class MealScheduler:

    def __init__(self, cpf, senha):
        self.auth = AuthHandler(cpf, senha)
        self.navigator = NavigationHandler()
        self.booker = BookingHandler()
        self.dias_para_agendar = []

    def configurar_dias_agendamento(self):
        dias = ask_schedule_days()
        if not dias:
            logging.error("Nenhum dia configurado.")
            return False

        self.dias_para_agendar = dias
        return True

    def executar_agendamentos(self):
        options = webdriver.ChromeOptions()
        options.add_argument('--disable-blink-features=AutomationControlled')

        driver = webdriver.Chrome(options=options)
        driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )

        if not self.auth.fazer_login(driver):
            return False

        if not self.auth.selecionar_vinculo(driver):
            return False

        if not self.navigator.navegar_para_agendamento(driver):
            return False

        for dia in self.dias_para_agendar:
            self.booker.agendar_dia(driver, dia)
            time.sleep(2)

        driver.quit()
        return True