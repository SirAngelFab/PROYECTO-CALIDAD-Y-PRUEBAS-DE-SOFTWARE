import os
import re
import unittest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = os.environ.get("PERUSHOP_URL", "http://localhost:3000").rstrip("/")
EVIDENCE = Path(__file__).resolve().parent / "evidencias"
PRODUCT_PATH = "/productos/sobrecamisa-olivo"


class PeruShopTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--window-size=1440,1000")
        self.browser = webdriver.Chrome(options=options)
        self.addCleanup(self.browser.quit)
        self.wait = WebDriverWait(self.browser, 15)

    def open(self, path):
        self.browser.get(BASE_URL + path)

    def button(self, text):
        locator = (By.XPATH, f"//button[normalize-space()='{text}']")
        return self.wait.until(EC.element_to_be_clickable(locator))

    def field(self, name):
        return self.wait.until(EC.visibility_of_element_located((By.NAME, name)))

    def screenshot(self, filename):
        self.assertTrue(self.browser.save_screenshot(str(EVIDENCE / filename)))

    def photo(self, color):
        label = f"Sobrecamisa Olivo · {color}"
        locator = (By.CSS_SELECTOR, f'[role="img"][aria-label="{label}"]')
        return self.wait.until(EC.visibility_of_element_located(locator))

    def photo_background(self, photo):
        background = photo.value_of_css_property("background-image")
        if background == "none":
            background = photo.find_element(By.XPATH, "./div").value_of_css_property(
                "background-image"
            )
        self.assertTrue(background.startswith("url("), background)
        return background

    def open_checkout(self):
        self.open(PRODUCT_PATH)
        self.button("Agregar al carrito").click()
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.TAG_NAME, "body"), "Sobrecamisa Olivo se agregó al carrito"
            )
        )
        self.open("/carrito")
        checkout = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'main a[href="/checkout"]'))
        )
        checkout.click()
        self.wait.until(EC.url_contains("/checkout"))

    def test_01_foto_cambia_de_olivo_a_arena(self):
        self.open(PRODUCT_PATH)
        original = self.photo_background(self.photo("Olivo"))
        self.button("Arena").click()
        variant = self.photo_background(self.photo("Arena"))
        self.assertNotEqual(original, variant, "Se conservó el mismo archivo de imagen.")
        self.assertEqual(self.button("Arena").get_attribute("aria-pressed"), "true")
        self.screenshot("selenium-01-variante.png")

    def test_02_checkout_valida_campos_obligatorios(self):
        self.open_checkout()
        self.button("Confirmar pedido").click()
        error = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//label[input[@name='nombre']]/span[.='Este campo es obligatorio']")
            )
        )
        self.assertTrue(error.is_displayed())
        self.assertTrue(self.button("Confirmar pedido").is_displayed())
        self.screenshot("selenium-02-validacion.png")

    def test_03_yape_de_prueba_y_pedido_en_historial(self):
        self.open("/login")
        email = "selenium@example.test"
        self.field("email").send_keys(email)
        self.field("password").send_keys("CompradorDemo123")
        self.button("Iniciar sesión").click()
        self.wait.until_not(EC.url_contains("/login"))

        self.open_checkout()
        details = {
            "nombre": "Comprador",
            "apellido": "Prueba",
            "email": email,
            "telefono": "900000000",
            "direccion": "Av. Ejemplo 123",
            "distrito": "Lima",
            "provincia": "Lima",
            "departamento": "Lima",
        }
        for name, value in details.items():
            self.field(name).send_keys(value)
        self.button("Yape / Plin").send_keys(Keys.ENTER)
        self.button("Generar QR de prueba").send_keys(Keys.ENTER)
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "figure svg")))
        self.screenshot("selenium-03-qr-demo.png")
        self.button("Confirmar pedido").click()

        history = self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Ver mis pedidos"))
        )
        confirmation = self.browser.find_element(By.CSS_SELECTOR, "main").text
        code = re.search(r"\bPS-[0-9A-F]{12}\b", confirmation)
        self.assertIsNotNone(code, "Falta el código del pedido confirmado.")
        history.click()
        self.wait.until(EC.url_contains("/mis-pedidos"))
        main = (By.TAG_NAME, "main")
        self.wait.until(EC.text_to_be_present_in_element(main, code.group()))
        summary = (By.XPATH, f"//summary[contains(., '{code.group()}')]")
        self.wait.until(EC.element_to_be_clickable(summary)).click()
        self.wait.until(EC.text_to_be_present_in_element(main, "Sobrecamisa Olivo"))
        self.screenshot("selenium-04-historial.png")


if __name__ == "__main__":
    print(f"PeruShop | URL: {BASE_URL}", flush=True)
    unittest.main(verbosity=2)
