from selenium.webdriver.common.by import By


class RestorePasswordPageLocators:
    PASSWORD_FIELD_ICON = (
        By.XPATH,
        "//div[contains(@class, 'input_type_password')]//div[@class='input__icon input__icon-action']",
    )
    PASSWORD_FIELD_ACTIVE = (By.XPATH, "//div[contains(@class, 'input_status_active')]")
    PASSWORD_FIELD_FOCUSED = (
        By.XPATH,
        "//div[contains(@class, 'input_status_active')]/label[contains(@class, 'input__placeholder-focused')]",
    )
    RESTORE_BUTTON_LOGIN_PAGE = (
        By.XPATH,
        "//a[contains(text(), 'Восстановить пароль')]",
    )
    RESTORE_HEADER = By.XPATH, "//div[contains(@class, 'Auth_login')]/h2"
    RESTORE_BUTTON = (
        By.XPATH,
        "//form[contains(@class, 'Auth_form__')]/button",
    )
    RESTORE_LABEL = By.XPATH, "//p[text()='Забыли пароль?']"
    EMAIL_FIELD = By.XPATH, "//input[@name='name']"
