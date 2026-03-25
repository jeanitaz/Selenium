import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.common.exceptions import TimeoutException

BASE_URL = "http://localhost:5173"

DELAY = 1.5

def setup_driver():
    service = Service()
    driver = webdriver.Edge(service=service)
    driver.maximize_window()
    return driver

def print_test_result(name, success, message=""):
    status = "PASÓ" if success else "FALLÓ"
    print(f"[{status}] {name} {f'- {message}' if message else ''}")

def test_1_login_vendedor(driver):
    try:
        driver.get(f"{BASE_URL}/login")
        wait = WebDriverWait(driver, 10)
        time.sleep(DELAY)
        
        driver.execute_script("window.localStorage.clear();")
        driver.refresh()
        time.sleep(DELAY)
        
        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Bienvenido de nuevo')]")))
        
        correo_test = "vendedor@gstore.com"
        contrasenia_test = "ventas1234"
        
        email_input = driver.find_element(By.XPATH, "//label[contains(text(), 'CORREO')]/..//input")
        password_input = driver.find_element(By.XPATH, "//label[contains(text(), 'CONTRASEÑA')]/..//input")
        
        print("Ingresando correo...")
        email_input.clear()
        email_input.send_keys(correo_test)
        time.sleep(DELAY)
        
        print("Ingresando contraseña...")
        password_input.clear()
        password_input.send_keys(contrasenia_test)
        time.sleep(DELAY)
        
        print("Haciendo click en INICIAR SESIÓN...")
        driver.find_element(By.XPATH, "//button[contains(text(), 'INICIAR SESIÓN')]").click()
        
        wait.until(EC.url_contains("/vendedor"))
        time.sleep(DELAY)
        print_test_result("Test 1: Login Vendedor", True, f"Redirigido a {driver.current_url}")
        return True
    except Exception as e:
        print_test_result("Test 1: Login Vendedor", False, str(e))
        return False

def test_2_login_cliente_y_juego(driver):
    try:
        driver.get(f"{BASE_URL}/login")
        wait = WebDriverWait(driver, 10)
        time.sleep(DELAY)
        
        driver.execute_script("window.localStorage.clear();")
        driver.refresh()
        time.sleep(DELAY)
        
        select_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "select.clean-select")))
        sel = Select(select_element)
        
        print("Cambiando rol a 'Cliente'...")
        sel.select_by_value("Cliente")
        time.sleep(DELAY * 2) 
        
        print("Haciendo click en INICIAR SESIÓN...")
        driver.find_element(By.XPATH, "//button[contains(text(), 'INICIAR SESIÓN')]").click()
        
        print("Esperando redirección al panel de cliente...")
        wait.until(EC.url_contains("/cliente"))
        time.sleep(DELAY)
        
        print("Buscando un juego en el panel de cliente...")
        tarjetas = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "game-card-epic")))
        
        if len(tarjetas) > 0:
            print(f"Haciendo click en el primer juego para ver descripción...")
            tarjetas[0].click()
            time.sleep(DELAY)
            
            wait.until(EC.url_contains("/juego/"))
            
            titulo_elemento = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "juego-titulo-main")))
            titulo_juego = titulo_elemento.text
            
            print_test_result("Test 2: Navegación a Descripción", True, f"Llegó exitosamente a la descripción de: {titulo_juego}")
            return True
        else:
            print_test_result("Test 2: Navegación a Descripción", False, "No se encontraron juegos en el panel del cliente")
            return False
    except Exception as e:
        print_test_result("Test 2: Navegación a Descripción", False, str(e))
        return False

def test_3_navegacion_catalogo(driver):
    try:
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)
        time.sleep(DELAY)
        
        print("Buscando botón de catálogo...")
        btn_catalogo = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Explorar Catálogo")))
        btn_catalogo.click()
        time.sleep(DELAY)
        
        wait.until(EC.url_contains("/catalogo"))
        print_test_result("Test 3: Navegación Catálogo", True, f"Ahora en: {driver.current_url}")
        return True
    except Exception as e:
        print_test_result("Test 3: Navegación Catálogo", False, str(e))
        return False

def test_4_detalle_producto_modal(driver):
    try:
        driver.get(f"{BASE_URL}/catalogo")
        wait = WebDriverWait(driver, 10)
        time.sleep(DELAY)
        
        tarjetas = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "soft-card")))
        
        if len(tarjetas) > 0:
            print("Abriendo detalles del primer producto...")
            tarjetas[0].click()
            time.sleep(DELAY * 2) 
            
            modal = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "cat-modal-content")))
            titulo_juego = modal.find_element(By.TAG_NAME, "h2").text
            
            print_test_result("Test 4: Detalle Producto", True, f"Modal abierto para: {titulo_juego}")
            return True
        else:
            print_test_result("Test 4: Detalle Producto", False, "No se encontraron juegos.")
            return False
    except Exception as e:
        print_test_result("Test 4: Detalle Producto", False, str(e))
        return False

def test_5_volver_al_inicio(driver):
    try:
        driver.get(f"{BASE_URL}/login")
        wait = WebDriverWait(driver, 10)
        time.sleep(DELAY)
        
        print("Haciendo click en 'Volver a la página principal'...")
        enlace_volver = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Volver a la página principal')]")))
        enlace_volver.click()
        time.sleep(DELAY)
        
        wait.until(EC.url_to_be(f"{BASE_URL}/"))
        print_test_result("Test 5: Volver al Inicio", True, "Regresó exitosamente a Home")
        return True
    except Exception as e:
        print_test_result("Test 5: Volver al Inicio", False, str(e))
        return False


if __name__ == "__main__":
    browser = setup_driver()
    
    try:
        tests = [
            test_1_login_vendedor,
            test_2_login_cliente_y_juego,
            test_3_navegacion_catalogo,
            test_4_detalle_producto_modal,
            test_5_volver_al_inicio
        ]
        
        for index, test_func in enumerate(tests, 1):
            test_func(browser)
            time.sleep(3) 
            
    finally:
        time.sleep(5)
        browser.quit()
