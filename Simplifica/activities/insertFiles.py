from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options


# ============================================================
# CONFIGURAÇÃO
# ============================================================
BASE_DIR = Path(__file__).resolve().parent

#-----------------------------------
# ALTERAR EL NOMBRE DEL DIRECTORIO
#-----------------------------------
FOLDER = Path(
    "/home/bqeducacion/Descargas/"
    "227994ARA-Lengua y Literatura 1º ESO Matices Aragón 1º ESO-11082026"
)

CHROME_DEBUGGER = "127.0.0.1:9222"

WAIT_TIME = 130

PROCESSED_FILE = BASE_DIR / "processed.txt"

# ============================================================
# PROGRESSO
# ============================================================

def load_processed():

    if not PROCESSED_FILE.exists():
        print("processed.txt não existe. Começando do zero.")
        return set()

    with PROCESSED_FILE.open("r", encoding="utf-8") as f:

        processed = {
            line.strip()
            for line in f
            if line.strip()
        }

    print(f"Arquivos registrados em processed.txt: {len(processed)}")

    for name in processed:
        print(f"  ✓ {name}")

    return processed

def mark_as_processed(file):
    """Registra um arquivo como processado."""

    with PROCESSED_FILE.open("a", encoding="utf-8") as f:
        f.write(file.name + "\n")

    print(
        f"✓ Registrado: {file.name}"
    )

    print(
        f"  processed.txt: {PROCESSED_FILE}"
    )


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
# IMPORTAÇÃO
# ============================================================

def import_file(driver, wait, file):

    print()
    print("=" * 60)
    print(f"Processando: {file.name}")
    print("=" * 60)

    # --------------------------------------------------------
    # 1. Campo de arquivo
    # --------------------------------------------------------

    file_input = wait.until(
        EC.presence_of_element_located(
            (By.ID, "file")
        )
    )

    file_input.send_keys(str(file))

    print("✓ Arquivo selecionado")

    # --------------------------------------------------------
    # 2. Campo com nome do arquivo
    # --------------------------------------------------------

    import_field = wait.until(
        EC.presence_of_element_located(
            (By.ID, "import")
        )
    )

    import_field.clear()
    import_field.send_keys(file.name)

    print("✓ Nome do arquivo preenchido")

    # --------------------------------------------------------
    # 3. Importar
    # --------------------------------------------------------

    import_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "btn-import")
        )
    )

    import_button.click()

    print("✓ Botão Importar clicado")

    # --------------------------------------------------------
    # 4. Esperar Confirmar importación
    # --------------------------------------------------------

    confirm_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "btn-confirm-import")
        )
    )

    print("✓ Confirmar importación disponível")

    # --------------------------------------------------------
    # 5. Confirmar
    # --------------------------------------------------------

    confirm_button.click()

    # --------------------------------------------------------
    # 5. Botao voltar
    # --------------------------------------------------------

    volver_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Volver']")
        )
    )

    print("✓ Botão Volver encontrado")

    volver_button.click()

    #esperar novamente o campo de importaçao do arquivo
    file_input = wait.until(
        EC.presence_of_element_located(
            (By.ID, "file")
        )
    )

    print("✓ Importação confirmada")

# ============================================================
# MAIN
# ============================================================

def main():

    # --------------------------------------------------------
    # Verificar diretório
    # --------------------------------------------------------

    if not FOLDER.exists():
        print(f"ERRO: diretório não existe:")
        print(FOLDER)
        return

    # --------------------------------------------------------
    # Encontrar arquivos
    # --------------------------------------------------------

    files = sorted(FOLDER.glob("*.docx"))

    print(f"Arquivos encontrados: {len(files)}")

    if not files:
        print("Nenhum arquivo .docx encontrado.")
        return

    # --------------------------------------------------------
    # Carregar progresso
    # --------------------------------------------------------

    processed = load_processed()

    print(f"Arquivos já processados: {len(processed)}")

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
    # Processar arquivos
    # --------------------------------------------------------

    for index, file in enumerate(files):

        print()
        print(f"[{index}] Arquivo atual: {file.name}")

        if file.name in processed:
            print("→ JÁ PROCESSADO. Pulando.")
            continue

        print("→ Ainda não processado.")

        try:

            import_file(
                driver,
                wait,
                file
            )

            # Só registra depois que tudo deu certo
            mark_as_processed(file)

            processed.add(file.name)

            print(
                f"✓ CONCLUÍDO: {file.name}"
            )

        except Exception as e:

            print()
            print("!" * 60)
            print("ERRO")
            print("!" * 60)

            print(f"Arquivo: {file.name}")
            print(f"Índice: {index}")
            print(f"Erro: {e}")

            print()
            print(
                "O processamento foi interrompido."
            )

            print(
                "Execute novamente para continuar."
            )

            break

    print()
    print("=" * 60)
    print("PROCESSAMENTO FINALIZADO")
    print("=" * 60)


if __name__ == "__main__":
    main()