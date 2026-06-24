import pytest
import requests
from selenium import webdriver
from pages.restore_password_page import RestorePasswordPage
from pages.profile_page import ProfilePage
from pages.main_page import MainPage
from pages.orders_page import OrdersPage
import urls
from data import Browser, UserData, IngregientsData


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        Browser.DRIVER_NAME = "chrome"
    else:
        driver = webdriver.Firefox()
        Browser.DRIVER_NAME = "firefox"
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def main_page(driver):
    page = MainPage(driver)
    page.go_to_url(urls.BASE_URL)
    return page


@pytest.fixture(scope="function")
def orders_page(driver):
    page = OrdersPage(driver)
    page.go_to_url(f"{urls.BASE_URL}{urls.ORDERS_URL}")
    return page


@pytest.fixture(scope="function")
def restore_password_page(driver):
    page = RestorePasswordPage(driver)
    page.go_to_url(f"{urls.BASE_URL}{urls.LOGIN_URL}")
    return page


@pytest.fixture(scope="function")
def login_user(driver, request):
    response = requests.post(urls.API_LOGIN_URL, data=UserData.REGISTERED_USER)
    data = response.json()
    if data.get("success") is True:
        accessToken = data.get("accessToken")
        refreshToken = data.get("refreshToken")
        page_type = request.param
        if page_type == "main":
            page = MainPage(driver)
        elif page_type == "profile":
            page = ProfilePage(driver)
        elif page_type == "orders":
            page = OrdersPage(driver)
        page.go_to_url(urls.BASE_URL)
        driver.execute_script("localStorage.clear();")
        driver.execute_script(f"localStorage.setItem('accessToken', '{accessToken}');")
        driver.execute_script(
            f"localStorage.setItem('refreshToken', '{refreshToken}');"
        )
        driver.refresh()
        return page
    else:
        return f"Пользователь не авторизован"


@pytest.fixture(scope="function")
def user_order():
    response = requests.post(urls.API_LOGIN_URL, data=UserData.REGISTERED_USER)
    data = response.json()
    accessToken = data.get("accessToken")
    response_order = requests.post(
        urls.API_ORDER_URL,
        data=IngregientsData.INGREDIENT_LIST,
        headers={"authorization": accessToken},
    )
    order_data = response_order.json()
    if order_data.get("success") is True:
        order_number = order_data.get("order").get("number")
        return order_number
    else:
        return response.text
