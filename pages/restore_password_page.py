import allure
from pages.base_page import BasePage
from locators.restore_password_page_locators import RestorePasswordPageLocators
from locators.base_page_locators import BasePageLocators
from data import UserData
import urls


class RestorePasswordPage(BasePage):

    @allure.step("Клик по кнопке «Восстановить пароль»")
    def go_to_restore_page(self):
        self.scroll_to_element(RestorePasswordPageLocators.RESTORE_LABEL)
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.find_element_with_wait(
            RestorePasswordPageLocators.RESTORE_BUTTON_LOGIN_PAGE
        )
        self.click_on_button(RestorePasswordPageLocators.RESTORE_BUTTON_LOGIN_PAGE)
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.RESTORE_FORM_URL}")

    @allure.step("Получение заголовка страницы")
    def get_header_restore_page(self):
        self.find_element_with_wait(RestorePasswordPageLocators.RESTORE_HEADER)
        return self.get_text_from_element(RestorePasswordPageLocators.RESTORE_HEADER)

    @allure.step("Получение текста кнопки")
    def get_button_name_restore_form(self):
        self.find_element_with_wait(RestorePasswordPageLocators.RESTORE_BUTTON)
        return self.get_text_from_element(RestorePasswordPageLocators.RESTORE_BUTTON)

    @allure.step("Ввод почты в поле")
    def fill_email_fiels(self):
        self.find_element_with_wait(RestorePasswordPageLocators.EMAIL_FIELD)
        self.add_text_to_element(
            RestorePasswordPageLocators.EMAIL_FIELD, UserData.REGISTERED_USER["email"]
        )

    @allure.step("Клик по кнопке «Восстановить»")
    def click_on_restore_button(self):
        self.click_on_button(RestorePasswordPageLocators.RESTORE_BUTTON)
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.RESET_PASSWORD_URL}")

    @allure.step("Клик по кнопке показать/скрыть пароль")
    def click_on_icon_password(self):
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.click_on_element(RestorePasswordPageLocators.PASSWORD_FIELD_ICON)
