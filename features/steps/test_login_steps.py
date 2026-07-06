from pytest_bdd import scenarios, given, when, then
from page.login_page import LoginPage

scenarios("../login.feature")

@given("que el usuario abre la página de SauceDemo",target_fixture="open_login_page")
def open_login_page(driver):

    page = LoginPage(driver)

    page.open_page()

    return page

@when('ingresa un usuario válido')
def enter_username(open_login_page):

    open_login_page.enter_username("standard_user")
    
@when('ingresa una contraseña válida')
def enter_password(open_login_page):

    open_login_page.enter_password("secret_sauce")
    
@when("presiona el botón Login")
def click_login(open_login_page):

    open_login_page.click_login()
    
@then("debería visualizar la página del inventario")
def login_success(open_login_page):

    assert open_login_page.is_login_succesful()