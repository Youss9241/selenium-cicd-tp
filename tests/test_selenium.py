import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
from calculator_page import CalculatorPage

class TestCalculator:

    @pytest.fixture(scope="class")
    def driver(self):
        chrome_options = Options()
        if os.getenv('CI'):
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-gpu')
            chrome_options.add_argument('--window-size=1920,1080')

        chrome_options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        service = Service(ChromeDriverManager(chrome_type="chromedriver", os_type="win64").install())

        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(10)
        yield driver
        driver.quit()

    def test_page_loads(self, driver):
        page = CalculatorPage(driver)
        page.load_page()
        assert "Calculatrice Simple" in driver.title
        assert page.get_result() == "" or page.get_result() is not None

    def test_addition(self, driver):
        page = CalculatorPage(driver)
        page.load_page()
        page.enter_first_number(10)
        page.enter_second_number(5)
        page.select_operation("add")
        page.click_calculate()
        assert "Résultat: 15" in page.get_result()

    def test_division_by_zero(self, driver):
        page = CalculatorPage(driver)
        page.load_page()
        page.enter_first_number(10)
        page.enter_second_number(0)
        page.select_operation("divide")
        page.click_calculate()
        assert "Erreur: Division par zéro" in page.get_result()

    def test_all_operations(self, driver):
        page = CalculatorPage(driver)
        page.load_page()
        operations = [
            ("add", 8, 2, "10"),
            ("subtract", 8, 2, "6"),
            ("multiply", 8, 2, "16"),
            ("divide", 8, 2, "4")
        ]
        for op, num1, num2, expected in operations:
            page.enter_first_number(num1)
            page.enter_second_number(num2)
            page.select_operation(op)
            page.click_calculate()
            assert f"Résultat: {expected}" in page.get_result()
            time.sleep(0.5)

    def test_page_load_time(self, driver):
        page = CalculatorPage(driver)
        start_time = time.time()
        page.load_page()
        load_time = time.time() - start_time
        print(f"Temps de chargement: {load_time:.2f} secondes")
        assert load_time < 3.0, f"Page trop lente à charger: {load_time:.2f}s"
