from selenium.webdriver.common.by import By


class OrdersPageLocators:
    FIRST_ORDER = (
        By.XPATH,
        "//div[contains(@class,'OrderHistory_textBox__')]/p[contains(@class, 'text text_type_digits-default')]",
    )
    MODAL_ORDER_STATUS = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal_opened__')]//p[contains(@class, 'undefined text text_type_main-default mb-15')]",
    )
    MODAL_ORDER = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal_opened')]//p[contains(text(), 'Выполнен')]",
    )
    ORDER_NUMBER_HISTORY = (
        By.XPATH,
        "//p[contains(@class,'text_type_digits-default')]",
    )
    ALL_ORDERS = (
        By.XPATH,
        "//div[contains(@class,'OrderHistory_textBox__')]/p[contains(@class, 'text text_type_digits-default')]",
    )
    TOTAL_ORDER_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p",
    )
    DAILY_ORDER_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p",
    )
    LAST_USER_ORDER = (
        By.XPATH,
        "//li[last()]//div[contains(@class,'OrderHistory_textBox__')]/p[contains(@class, 'text text_type_digits-default')]",
    )
    ORDER_IN_WORK = By.XPATH, "//ul[contains(@class,'OrderFeed_orderListReady__')]"

    MODAL_NEW_ORDER = (
        By.XPATH,
        "//h2[contains(@class,'text_type_digits-large')]",
    )
    CLOSE_MODAL_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Modal_modal__close_modified__')]",
    )
