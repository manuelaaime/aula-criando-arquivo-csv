from selenium import webdriver
from selenium.webdriver.common.by import By
import os
from time import sleep
driver = webdriver.Chrome()
driver.get('https://open.spotify.com/playlist/433UkoLyWqeX9tlvEPOExA')

# Aguardar o carregamento da página
sleep(5)

# 1. Localizar os Títulos das Músicas (Body Medium)
titulos = driver.find_elements(By.XPATH, "//div[@data-encore-id='text' and contains(@class, 'encore-text-body-medium')]")

# 2. Localizar os Artistas (Body Small)
# O Selenium pegará o texto de todos os links <a> dentro dessa div automaticamente
artistas_containers = driver.find_elements(By.XPATH, "//div[@data-encore-id='text' and contains(@class, 'encore-text-body-small')]")

# Percorrer as listas e salvar no arquivo CSV
for titulo, artista_container in zip(titulos, artistas_containers):
    nome_musica = titulo.text
    nomes_artistas = artista_container.text # Isso pega "Artista 1, Artista 2, etc"
    
    with open('musicas_spotify.csv', 'a', encoding='utf-8') as arquivo:
        # Usei ";" como separador para não confundir com a vírgula dos nomes dos artistas
        arquivo.write(f'{nome_musica}; {nomes_artistas}{os.linesep}')
input('')