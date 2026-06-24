import allure
from locators.restore_password_page_locators import RestorePasswordPageLocators
from data import RestorePassworPageData


class TestRestorePasswordPage:
    @allure.title(
        "Переход на страницу восстановления пароля по кнопке «Восстановить пароль»"
    )
    def test_go_to_restore_page(self, restore_password_page):
        restore_password_page.go_to_restore_page()
        header = restore_password_page.get_header_restore_page()
        button = restore_password_page.get_button_name_restore_form()
        assert (
            header == RestorePassworPageData.RESTORE_HEADER
            and button == RestorePassworPageData.SEND_RESTORE_BUTTON
        )

    @allure.title("Отправка формы восстановления пароля")
    def test_restore_form(self, restore_password_page):
        restore_password_page.go_to_restore_page()
        restore_password_page.fill_email_fiels()
        restore_password_page.click_on_restore_button()
        header = restore_password_page.get_header_restore_page()
        button = restore_password_page.get_button_name_restore_form()
        assert (
            header == RestorePassworPageData.RESTORE_HEADER
            and button == RestorePassworPageData.CONFIRM_RESTORE_BUTTON
        )

    @allure.title("Проверка восстановления пароля")
    def test_password_field_active(self, restore_password_page):
        restore_password_page.go_to_restore_page()
        restore_password_page.fill_email_fiels()
        restore_password_page.click_on_restore_button()
        restore_password_page.click_on_icon_password()
        assert restore_password_page.find_element_with_wait(
            RestorePasswordPageLocators.PASSWORD_FIELD_ACTIVE
        ) and restore_password_page.find_element_with_wait(
            RestorePasswordPageLocators.PASSWORD_FIELD_FOCUSED
        )
