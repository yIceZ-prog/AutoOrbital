import time
import logging
import pyautogui
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AuthHandler:

    def __init__(self, cpf, senha):
        self.url_site = "https://orbital.iffarroupilha.edu.br/login"
        self.cpf = cpf
        self.senha = senha

    def fazer_login(self, driver):
        try:
            logging.info("Iniciando login...")
            driver.get(self.url_site)
            time.sleep(2)

            campo_cpf = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, "login"))
            )
            campo_cpf.clear()
            campo_cpf.send_keys(self.cpf)

            campo_senha = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.ID, "senha"))
            )
            campo_senha.clear()
            campo_senha.send_keys(self.senha)

            botao_login = driver.find_element(
                By.XPATH,
                "//button[@type='submit' and contains(@class, 'btn-success')]"
            )
            botao_login.click()
            time.sleep(3)

            if "login" in driver.current_url.lower():
                logging.error("Falha no login")
                return False

            logging.info("Login realizado com sucesso")
            return True
        except Exception as e:
            logging.error(f"Erro durante o login: {e}")
            return False

    def selecionar_vinculo(self, driver):
        try:
            # Aguarda o carregamento da tela
            time.sleep(2)

            pyautogui.moveTo(333, 410, duration=0.01)
            pyautogui.click()
            time.sleep(0.5)
            pyautogui.moveTo(392, 465, duration=0.01)
            pyautogui.click()
            time.sleep(0.5)

            logging.info("Movimento do mouse realizado para ativar a tela.")

            botao_acessar = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[contains(., 'Acessar Orbital')]")
                )
            )
            botao_acessar.click()

            logging.info("Botão 'Acessar Orbital' clicado com sucesso.")
            return True

        except Exception as e:
            logging.error(f"Erro ao selecionar vínculo: {e}")
            return False