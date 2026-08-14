from pathlib import Path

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


def connect_to_chrome():

    options = Options()

    options.add_experimental_option(
        "debuggerAddress",
        CHROME_DEBUGGER
    )

    driver = webdriver.Chrome(options=options)

    return driver

def delete_files(driver, wait):

    driver.refresh()

    wait.until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

    select_element = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "rp")
        )
    )

    select_element.click()
    select_element.send_keys("100")
    select_element.send_keys(Keys.ENTER)

    print("✓ 100 selecionado.")


    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "button-search")
        )
    )

    search_button.click()

    print("✓ clicado lupa")    

    check_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "check-all")
        )
    )

    check_button.click()

    print("✓ clicado check all")        

    remove_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "remove-checked-questions")
        )
    )

    remove_button.click()

    print("✓ clicado remove")      

    confirm_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "button-0")
        )
    )

    confirm_button.click()

    print("✓ clicado confirm")           

def main():

    driver = connect_to_chrome()

    wait = WebDriverWait(
        driver,
        WAIT_TIME
    )

    for i in range(10):

        delete_files(driver, wait)


if __name__ == "__main__":
    main()