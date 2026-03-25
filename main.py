import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.common.exceptions import TimeoutException

service = Service()
driver = webdriver.Edge(service=service)

try:
    url = "http://localhost:5173/login"
    print(f"Navegando a {url}...")
    driver.get(url)
    
    wait = WebDriverWait(driver, 15)
    
    if "/vendedor" in driver.current_url:
        print("Ya pareces estar logueado (redireccionado a /vendedor).")
    
    print("Esperando a que la página de login cargue...")
    try:
        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Bienvenido de nuevo')]")))
        print("Página de login cargada correctamente.")
    except TimeoutException:
        print(f"Aviso: No se encontró 'Bienvenido de nuevo'. URL actual: {driver.current_url}")
        if "/vendedor" in driver.current_url:
            print("Confirmado: Redirigido a dashboard. No es necesario loguearse.")
        else:
            print("Título de la página:", driver.title)
    
    if "/vendedor" not in driver.current_url:
        rol_test = "Vendedor"
        correo_test = "vendedor@gstore.com"
        contrasenia_test = "ventas1234"

        print(f"Iniciando sesión como {rol_test}...")

        try:
            select_element = driver.find_element(By.CSS_SELECTOR, "select.clean-select")
            sel = Select(select_element)
            sel.select_by_value(rol_test)
        except Exception as e:
            print(f"No se pudo cambiar el rol: {e}")

        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[contains(text(), 'CORREO')]/..//input")))
        password_input = driver.find_element(By.XPATH, "//label[contains(text(), 'CONTRASEÑA')]/..//input")
        
        email_input.clear()
        email_input.send_keys(correo_test)
        
        password_input.clear()
        password_input.send_keys(contrasenia_test)

        print("Haciendo click en INICIAR SESIÓN...")
        login_button = driver.find_element(By.XPATH, "//button[contains(text(), 'INICIAR SESIÓN')]")
        login_button.click()
        wait.until(EC.url_contains("/vendedor"))
        print("¡Login exitoso! Ahora en:", driver.current_url)

    time.sleep(5)

except Exception as e:
    print(f"Ocurrió un error: {e}")

finally:
    print("Cerrando navegador en 5 segundos...")
    time.sleep(5)
    driver.quit()


 