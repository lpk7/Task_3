from selenium.webdriver.common.by import By


class ProfilePageLocators:
    PROFILE_BUTTON = (
        By.XPATH,
        "//a[contains(@class, 'AppHeader_header__')]/p[text()='Личный Кабинет']",
    )
    LOGOUT_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Account_button__') and text()='Выход']",
    )
    PROFILE_FIELDS = (
        By.XPATH,
        "//ul[contains(@class, 'Profile_profileList__')]/li",
    )
    ORDERS_HISTORY_BUTTON_ACTIVE = (
        By.XPATH,
        "//a[contains(@class, 'Account_link_active__') and text()='История заказов']",
    )
    LOGIN_FORM = By.XPATH, "//div[contains(@class, 'Auth_login__')]/h2[text()='Вход']"
