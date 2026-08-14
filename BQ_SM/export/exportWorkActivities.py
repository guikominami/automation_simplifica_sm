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
SUBJECTS_FILE = BASE_DIR / "data.json"

# ============================================================
# CARREGAR SUBJECTS
# ============================================================

with SUBJECTS_FILE.open("r", encoding="utf-8") as f:
    data = json.load(f)

config = data["config"]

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

    proyecto = config["proyecto"]
    region = config["region"]
    curso = config["curso"]
    origen = config["origen"]    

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
    # Link Trabajos de exportación
    # --------------------------------------------------------

    asignaturas = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Trabajos de exportación']")
        )
    )

    asignaturas.click()

    print("✓ Link Trabajos de exportación clicado.")


    # --------------------------------------------------------
    # Añadir nueva
    # --------------------------------------------------------

    add_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='A?adir nueva']")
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
        proyecto
    )

    # --------------------------------------------------------
    # Comunidad
    # --------------------------------------------------------
    select_option(
        driver,
        wait,
        region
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
    # idioma
    # --------------------------------------------------------

    select_option(
        driver,
        wait,
        "Mantener idioma original"
    )

    # --------------------------------------------------------
    # Comunidad
    # --------------------------------------------------------

    option = driver.find_element(
        By.XPATH,
        f'//li[@role="option" and normalize-space()="{origen}"]'
    )

    option.click()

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
    for item in data["maps"]:

        try:

            add_new(
                driver,
                wait,
                item
            )


        except Exception as e:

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