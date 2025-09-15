
import sys
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException

URL = "https://www.google.com"
EXPECTED_IN_TITLE = "Google"

def run_test():
    opts = Options()
    opts.add_argument("--start-maximized")
    # Descomente se quiser rodar sem abrir janela (modo headless)
    # opts.add_argument("--headless=new")

    try:
        driver = webdriver.Chrome(options=opts)  # Selenium Manager baixa o driver automaticamente
    except WebDriverException as e:
        print(f"[ERRO] Não foi possível iniciar o Chrome: {e}")
        return False, "Chrome init failed"

    try:
        driver.get(URL)
        time.sleep(1.5)  # aguarda carregamento
        title = driver.title or ""
        passed = EXPECTED_IN_TITLE in title
        print(f"[INFO] Título obtido: '{title}'")
        print(f"[RESULT] {'PASS' if passed else 'FAIL'} — Esperado conter: '{EXPECTED_IN_TITLE}'")
        return passed, title
    except Exception as e:
        print(f"[ERRO] Falha ao executar o teste: {e}")
        return False, str(e)
    finally:
        try:
            driver.quit()
        except Exception:
            pass

def write_report(passed: bool, detail: str):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "PASS" if passed else "FAIL"
    content = (
        f"=== Selenium Test Report ===\n"
        f"Data/Hora: {stamp}\n"
        f"URL: {URL}\n"
        f"Esperado no título: {EXPECTED_IN_TITLE}\n"
        f"Resultado: {status}\n"
        f"Detalhe: {detail}\n"
    )
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(content)
    print("[INFO] Relatório salvo em report.txt")

if __name__ == "__main__":
    ok, info = run_test()
    write_report(ok, info)
    sys.exit(0 if ok else 1)
