from pathlib import Path
import json

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys


# ============================================================
# CONFIGURAÇÃO
# ============================================================

CHROME_DEBUGGER = "127.0.0.1:9222"
WAIT_TIME = 10

BASE_DIR = Path(__file__).resolve().parent
SUBJECTS_FILE = BASE_DIR / "subjects.json"

# ============================================================
# CARREGAR SUBJECTS
# ============================================================

with SUBJECTS_FILE.open("r", encoding="utf-8") as f:
    data = json.load(f)

config = data["config"]
subjects = data["subjects"]

# ============================================================
# SELENIUM
# ============================================================

def connect_to_chrome():

    options = Options()

    options.add_experimental_option(
        "debuggerAddress",
        CHROME_DEBUGGER
    )

    driver = webdriver.Chrome(options=options)

    return driver

# ============================================================
# SELECIONAR OPTION
# ============================================================

def select_option(driver, wait, text):

    select_element = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                f"//select[option[normalize-space()='{text}']]"
            )
        )
    )

    select_element.click()
    select_element.send_keys(text)
    select_element.send_keys(Keys.ENTER)

    print(f"✓ {text} selecionado.")

# ============================================================
# ADD NEW SIGNATURE
# ============================================================

def add_new(driver, wait, subject):

    area = config["area"]
    etapa = config["etapa"]
    ciclo = config["ciclo"]
    curso = config["curso"]    

    comunidad = subject["comunidad"]
    nombre_text = subject["nombre"]
    codigo_text = subject["codigo"]

    # --------------------------------------------------------
    # Se houver janela aberta, fechar
    # --------------------------------------------------------

    close_buttons = driver.find_elements(
        By.CSS_SELECTOR,
        "button[aria-label='Cerrar']"
    )

    if close_buttons:

        close_buttons[0].click()

        print("✓ Janela fechada")

    else:

        print("→ Nenhuma janela para fechar")


    # --------------------------------------------------------
    # Link Asignaturas
    # --------------------------------------------------------

    asignaturas = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Asignaturas']")
        )
    )

    asignaturas.click()

    print("✓ Link Asignaturas clicado.")


    # --------------------------------------------------------
    # Añadir nueva
    # --------------------------------------------------------

    add_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Añadir nueva']")
        )
    )

    add_button.click()

    print("✓ Botón Añadir nueva clicado.")


    # --------------------------------------------------------
    # Proyecto
    # --------------------------------------------------------

    select_option(
        driver,
        wait,
        "Matices"
    )


    # --------------------------------------------------------
    # Área
    # --------------------------------------------------------

    select_option(
        driver,
        wait,
        area
    )


    # --------------------------------------------------------
    # Etapa
    # --------------------------------------------------------

    select_option(
        driver,
        wait,
        etapa
    )


    # --------------------------------------------------------
    # Ciclo
    # --------------------------------------------------------

    select_option(
        driver,
        wait,
        ciclo
    )


    # --------------------------------------------------------
    # Curso
    # --------------------------------------------------------

    select_option(
        driver,
        wait,
        curso
    )


    # --------------------------------------------------------
    # Comunidad
    # --------------------------------------------------------

    location = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "input.combobox-input[role='combobox']"
            )
        )
    )

    location.click()
    location.clear()

    location.send_keys(comunidad)

    # Esperar o combobox abrir

    wait.until(
        lambda d:
            location.get_attribute("aria-expanded") == "true"
    )

    # Esperar a opção aparecer

    option = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                f"//*[@role='option' and normalize-space()='{comunidad}']"
            )
        )
    )

    option.click()

    print(
        f"✓ Comunidad seleccionada: {comunidad}"
    )


    # --------------------------------------------------------
    # Nombre
    # --------------------------------------------------------

    nombre = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//label[span[normalize-space()='Nombre']]//input"
            )
        )
    )

    nombre.click()
    nombre.clear()
    nombre.send_keys(nombre_text)

    print(
        f"✓ Nombre inserido: {nombre_text}"
    )


    # --------------------------------------------------------
    # Código
    # --------------------------------------------------------

    codigo = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//label[span[normalize-space()='Código']]//input"
            )
        )
    )

    codigo.click()
    codigo.clear()
    codigo.send_keys(codigo_text)

    print(
        f"✓ Código inserido: {codigo_text}"
    )

    # --------------------------------------------------------
    # Guardar
    # --------------------------------------------------------

    guardar_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[@type='submit' and normalize-space()='Guardar']")
        )
    )

    guardar_button.click()

    print("✓ Botón Guardar clicado.")    


# ============================================================
# MAIN
# ============================================================

def main():

    # --------------------------------------------------------
    # Conectar ao Chrome
    # --------------------------------------------------------

    driver = connect_to_chrome()

    wait = WebDriverWait(
        driver,
        WAIT_TIME
    )

    print()
    print("Chrome conectado.")
    print("Página atual:")
    print(driver.current_url)


    # --------------------------------------------------------
    # Percorrer todo o subjects.json
    # --------------------------------------------------------

    for key, subject in subjects.items():

        print()
        print("=" * 60)
        print(f"PROCESSANDO: {key}")
        print("=" * 60)

        print(
            f"Comunidad: {subject['comunidad']}"
        )

        print(
            f"Nombre:    {subject['nombre']}"
        )

        print(
            f"Código:    {subject['codigo']}"
        )


        try:

            add_new(
                driver,
                wait,
                subject
            )

            print()
            print(
                f"✓ {key} processado com sucesso."
            )


        except Exception as e:

            print()
            print("!" * 60)
            print(f"ERRO EM: {key}")
            print("!" * 60)

            print(
                f"Erro: {e}"
            )

            print()
            print(
                "→ Pulando para o próximo subject."
            )


    print()
    print("=" * 60)
    print("PROCESSAMENTO FINALIZADO")
    print("=" * 60)


# ============================================================
# EXECUTAR
# ============================================================

if __name__ == "__main__":
    main()