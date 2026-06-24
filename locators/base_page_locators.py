from selenium.webdriver.common.by import By


class BasePageLocators:
    OVERLAY = By.XPATH, "//div[@class='Modal_modal_overlay__x2ZCr']"
    ORDERS_FEED_BUTTON = (
        By.XPATH,
        "//header[contains(@class, 'AppHeader_header__')]//p[text()='Лента Заказов']",
    )
    ORDERS_HISTORY_BUTTON = (
        By.XPATH,
        "//a[contains(@class, 'Account_link__') and text()='История заказов']",
    )
