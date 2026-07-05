import os
from datetime import datetime
import pytest
import pytest_html
from utils.logger import logger
from selenium import webdriver
from page.login_page import LoginPage
from page.inventory_page import InventoryPage
from utils.data_reader import read_csv


@pytest.fixture
def driver():

    logger.info("Inicializando ChromeDriver")

    options = webdriver.ChromeOptions()

    options.add_argument("--incognito")
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    logger.info("ChromeDriver iniciado correctamente")

    yield driver

    logger.info("Cerrando navegador")

    driver.quit()


@pytest.fixture
def login_p(driver):

    return LoginPage(driver)


@pytest.fixture
def inventory_page(driver):

    page = LoginPage(driver)

    user = read_csv("data/login.csv")[0]

    page.login(user["username"], user["password"])

    return InventoryPage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    if call.when == "call":

        logger.info("=" * 60)

        logger.info(f"Iniciando test: {item.name}")

    outcome = yield

    report = outcome.get_result()
    
    if report.when == "call":

        if report.passed:

            logger.info(f"Test finalizado correctamente: {item.name}")

    elif report.failed:

        logger.error(f"Test fallido: {item.name}")

    elif report.skipped:

        logger.warning(f"Test omitido: {item.name}")

    extra = getattr(report, "extras", [])

    if report.when == "call":

        driver = item.funcargs.get("driver")

        if driver:

            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            status = "PASSED" if report.passed else "FAILED"

            screenshot_name = f"screenshots/" f"{item.name}_{status}_{timestamp}.png"

            driver.save_screenshot(screenshot_name)
            
            logger.info(f"Captura guardada: {screenshot_name}")

            if os.path.exists(screenshot_name):

                html = f"""
                <div>
                    <p>{status}</p>
                    <img src="{screenshot_name}"
                    width="600">
                </div>
                """

                extra.append(pytest_html.extras.html(html))

        report.extras = extra
