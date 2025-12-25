import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class NavigationHandler:

    def navegar_para_agendamento(self, driver):
        try:
            botao_agendar = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//a[@href='/refeitorio/agendamento/create']")
                )
            )
            botao_agendar.click()
            time.sleep(3)
            return True
        except Exception as e:
            logging.error(f"Erro ao navegar para agendamento: {e}")
            return False
