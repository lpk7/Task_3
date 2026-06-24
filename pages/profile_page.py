import allure
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators
from locators.base_page_locators import BasePageLocators
import urls


class ProfilePage(BasePage):
    @allure.step("Клик по кнопке «Личный кабинет»")
    def go_to_profile(self):
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.find_element_with_wait(ProfilePageLocators.PROFILE_BUTTON)
        self.click_on_button(ProfilePageLocators.PROFILE_BUTTON)
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.PROFILE_URL}")
        self.find_element_with_wait(ProfilePageLocators.PROFILE_FIELDS)
        return self.find_elements_with_wait(ProfilePageLocators.PROFILE_FIELDS)

    @allure.step("Клик на ")
    def go_to_odrers_history(self):
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.PROFILE_URL}")
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.find_element_with_wait(BasePageLocators.ORDERS_HISTORY_BUTTON)
        self.click_on_button(BasePageLocators.ORDERS_HISTORY_BUTTON)

    @allure.step("Проверка изменения класса у активной кнопки «История заказов»")
    def get_text_button_with_active_class(self):
        return self.get_text_from_element(
            ProfilePageLocators.ORDERS_HISTORY_BUTTON_ACTIVE
        )

    @allure.step("Выход из аккаунта")
    def logout(self):
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.PROFILE_URL}")
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.find_element_with_wait(ProfilePageLocators.LOGOUT_BUTTON)
        self.click_on_button(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Проверка открытия страницы авторизации после выхода из аккаунта")
    def get_text_login_page_header(self):
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.LOGIN_URL}")
        return self.get_text_from_element(ProfilePageLocators.LOGIN_FORM)
