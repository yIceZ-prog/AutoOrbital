import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BookingHandler:

    def agendar_dia(self, driver, dia):
        try:
            actions = ActionChains(driver)

            campo_data = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//input[@placeholder='Selecione...']")
                )
            )
            actions.move_to_element(campo_data).click().perform()
            time.sleep(1)

            celula_dia = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"//td[contains(@class, 'cell') and div[text()='{dia}']]")
                )
            )
            actions.move_to_element(celula_dia).click().perform()
            time.sleep(1)

            checkbox_almoco = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "al"))
            )
            if not checkbox_almoco.is_selected():
                actions.move_to_element(checkbox_almoco).click().perform()

            botao_salvar = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Salvar')]"))
            )
            actions.move_to_element(botao_salvar).click().perform()
            time.sleep(6.5)

            return True
        except Exception as e:
            logging.error(f"Erro ao agendar dia {dia}: {e}")
            return False
