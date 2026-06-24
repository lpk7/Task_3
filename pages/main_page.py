import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
import urls


class MainPage(BasePage):
    @allure.step("Клик на кнопку «Конструктор»")
    def click_on_constructor(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR_BUTTON)
        self.wait_for_exact_url(urls.BASE_URL)

    @allure.step("Получение заголовка страницы")
    def get_header_text(self):
        return self.get_text_from_element(MainPageLocators.CONSTRUCTOR_HEADER)

    @allure.step("Клик на кнопку «Лента заказов»")
    def click_on_orders_feed(self):
        self.click_on_element(MainPageLocators.ORDERS_FEED_BUTTON)
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.ORDERS_URL}")

    @allure.step("Клик на ингедиент»")
    def open_ingredient_details(self, locator):
        self.scroll_to_element(locator)
        self.click_on_element(locator)

    @allure.step("Клик на булку»")
    def open_bun_details(self):
        self.click_on_element(MainPageLocators.BUN)

    @allure.step("Проверка окна деталей ингредиента")
    def ingredient_details(self):
        self.find_element_with_wait(MainPageLocators.HEADER_DETAILS_MODAL)
        header = self.get_text_from_element(MainPageLocators.HEADER_DETAILS_MODAL)
        ingredient_name = self.get_text_from_element(
            MainPageLocators.DETAILS_MODAL_INDREGIENT_NAME
        )
        return header, ingredient_name

    @allure.step("Закрытие окна деталей ингредиента по крестику")
    def close_ingredient_details(self):
        self.click_on_button(MainPageLocators.CLOSE_BUTTON_DETAILS_MODAL)

    @allure.step("Проверка закрытия окна деталей ингредиента")
    def check_close_ingredient_details(self):
        return self.find_elements_with_wait(MainPageLocators.HEADER_DETAILS_MODAL)

    @allure.step("Добавление ингредиента в заказ")
    def add_ingredient_to_order_cart(self):
        self.drag_and_drop_element(MainPageLocators.BUN, MainPageLocators.ORDER_CART)

    @allure.step("Добавление ингредиентов в заказ")
    def add_ingredients_to_cart(self):
        self.drag_and_drop_element(MainPageLocators.BUN, MainPageLocators.ORDER_CART)
        self.drag_and_drop_element(
            MainPageLocators.FILLING, MainPageLocators.ORDER_CART
        )
        self.drag_and_drop_element(MainPageLocators.SAUCE, MainPageLocators.ORDER_CART)
        self.drag_and_drop_element(
            MainPageLocators.FILLING_2, MainPageLocators.ORDER_CART
        )

    @allure.step("Получение каунтера ингредиента")
    def counter_value(self):
        counter = self.get_text_from_element(MainPageLocators.BUN_COUNTER)
        return int(counter)

    @allure.step("Клик на оформить заказ")
    def confirm_order(self):
        self.scroll_to_element(MainPageLocators.CONFIRM_ORDER_BUTTON)
        self.click_on_element(MainPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Проверка модального окна")
    def check_confirm_order_modal(self):
        return self.get_text_from_element(MainPageLocators.SUCCESS_CONFIRM_ORDER)
