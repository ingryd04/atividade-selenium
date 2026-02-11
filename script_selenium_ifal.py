from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time
import os

pasta = "alunos_ativos_ifal_html"

if not os.path.exists(pasta):
    os.makedirs(pasta)

driver = webdriver.Firefox()

driver.get("https://sig.ifal.edu.br/sigaa/verTelaLogin.do")

time.sleep(10)

html = driver.page_source

with open(f"{pasta}/pagina.html", "w", encoding="utf-8") as f:
    f.write(html)

driver.quit()
