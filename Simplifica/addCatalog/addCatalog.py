from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import json
# ============================================================
# CONFIGURAÇÃO
# ============================================================

CHROME_DEBUGGER = "127.0.0.1:9222"

WAIT_TIME = 120

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "competencias.json"

with open(DATA_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)


def connect_to_chrome():

    options = Options()

    options.add_experimental_option(
        "debuggerAddress",
        CHROME_DEBUGGER
    )

    driver = webdriver.Chrome(options=options)

    return driver

def access_main_project(driver, wait):

    # --------------------------------------------------------
    # Esperar proyecto Matices
    # --------------------------------------------------------
    parent_breadcrumb = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//a[contains(@class, 'link-breadcrumb')][.//span[normalize-space()='(Proyecto SM)']]"
            )
        )
    )

    parent_breadcrumb.click()

    print("✓ Voltou para Proyecto SM.")

    wait.until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                "td.sub_col.text-center.app_col div.application-circle-green.circleApp"
            )
        )
    )

    print("✓ Página de Matices carregada.")    

def add_new_content(driver, wait, content_type, name):

    add_content_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-content")
        )
    )

    add_content_button.click()

    print("✓ button Añadir contenido.")    

    # --------------------------------------------------------
    # Modal Añadir contenido
    # --------------------------------------------------------    

    content_name_field = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "content_name")
        )
    )

    print("✓ Modal Añadir aberta.")

    # --------------------------------------------------------
    # Tipo de contenido
    # --------------------------------------------------------

    wait.until(
        EC.text_to_be_present_in_element(
            (
                By.ID,
                "select2-content_type-container"
            ),
            content_type
        )
    )

    print(f"✓ Tipo {name} confirmado.")

    # --------------------------------------------------------
    # Nombre
    # --------------------------------------------------------

    content_name_field = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "content_name")
        )
    )    

    content_name_field.clear()
    content_name_field.send_keys(name)

    print("✓ Nombre inserido.")

    # --------------------------------------------------------
    # Button salvar
    # --------------------------------------------------------

    button_salvar = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "btn-save")
        )
    )    

    button_salvar.click()


    print("✓ Button salvar clicado.")

def access_add_content_child(driver, wait, name):

    # --------------------------------------------------------
    # Esperar conteúdo aparecer na lista
    # --------------------------------------------------------

    content_link = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                f"//a[contains(@class, 'link-content') and normalize-space()='{name}']"
            )
        )
    )

    content_link.click()

    print(
        f"✓ Conteúdo encontrado na lista: {name}"
    )    
    
    # Esperar carregamento da página
    wait.until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) == "complete"
    )

    # Esperar o breadcrumb dinâmico
    wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//ul[@id='type-breadcrumb']//span[normalize-space()='(Competencia específica)']"
            )
        )
    )

    print("✓ Competencia específica registrada.")

def wait_content_child(driver, wait, name):

    # --------------------------------------------------------
    # Esperar conteúdo do filho aparecer na lista
    # --------------------------------------------------------

    filho = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                f"//td[@class='sub_col' and normalize-space()='{name}']"
            )
        )
    )

    print(f"✓ '{name}' encontrado.")
    

def main():

    driver = connect_to_chrome()

    wait = WebDriverWait(
        driver,
        WAIT_TIME
    )

    for competencia in data["competencias_especificas"]:

        # ----------------------------------------------------
        # Competencia específica
        # ----------------------------------------------------

        competencia_name = competencia["descripcion"]

        print()
        print("=" * 60)
        print(f"Competencia: {competencia_name}")
        print("=" * 60)        

        add_new_content(driver, wait, "Competencia específica", competencia_name)
        access_add_content_child(driver, wait, competencia_name)

        # ----------------------------------------------------
        # Criterios de evaluación
        # ----------------------------------------------------
        for criterio in competencia["criterios_evaluacion"]:    

            criterio_name = criterio        
            add_new_content(driver, wait, "Criterio de evaluación", criterio_name)
            wait_content_child(driver, wait, criterio_name)

        access_main_project(driver, wait)            
    
    


if __name__ == "__main__":
    main()