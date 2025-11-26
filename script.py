from bs4 import BeautifulSoup
from selenium import webdriver
import time

driver = webdriver.Firefox()
driver.get("https://www2.ifal.edu.br/o-ifal/ensino")
time.sleep(3)
pagina = driver.page_source
driver.quit()
soup = BeautifulSoup(pagina, 'html.parser')
content_div = soup.find('div', id='wrapper')
if content_div:
    conteudo_texto = content_div.get_text(separator='\n', strip=True)
    with open("conteudo.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(conteudo_texto)
    print("Conteúdo extraído e salvo em 'conteudo.txt'")
else:
    print("Não foi possível encontrar o conteúdo principal da página.")

