import allure
from pages.base_page import BasePage
from locators.orders_page_locators import OrdersPageLocators
from locators.base_page_locators import BasePageLocators
from locators.profile_page_locators import ProfilePageLocators
from locators.main_page_locators import MainPageLocators
import urls


class OrdersPage(BasePage):

    @allure.step("Переход на страницу «Лента заказов»")
    def go_to_orders_feed(self):
        self.click_on_button(BasePageLocators.ORDERS_FEED_BUTTON)
        self.find_element_with_wait(OrdersPageLocators.FIRST_ORDER)

    @allure.step("Переход на главную страницу")
    def go_to_main_page(self):
        self.go_to_url(urls.BASE_URL)

    @allure.step("Клик на заказ")
    def click_on_order(self):
        self.click_on_button(OrdersPageLocators.FIRST_ORDER)

    @allure.step("Проверка статуса заказа в окне деталей заказа")
    def check_order_status(self):
        return self.get_text_from_element(OrdersPageLocators.MODAL_ORDER_STATUS)

    @allure.step("Переход на страницу «История заказов»")
    def go_to_order_history(self):
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.find_element_with_wait(ProfilePageLocators.PROFILE_BUTTON)
        self.click_on_button(ProfilePageLocators.PROFILE_BUTTON)
        self.wait_for_exact_url(f"{urls.BASE_URL}{urls.PROFILE_URL}")
        self.wait_overlay_disappear(BasePageLocators.OVERLAY)
        self.find_element_with_wait(BasePageLocators.ORDERS_HISTORY_BUTTON)
        self.click_on_button(BasePageLocators.ORDERS_HISTORY_BUTTON)

    @allure.step("Получение списка номеров заказов")
    def get_orders_number(self):
        return self.find_elements_with_wait(OrdersPageLocators.ALL_ORDERS)

    @allure.step("Проверка списка номеров заказов")
    def check_orders_number_value(self, order_number, orders_number_list):
        found_orders = []
        for number in orders_number_list:
            if number.text == order_number:
                found_orders.append(number.text)
        return found_orders

    @allure.step("Получение номера последнего сделанного заказа")
    def get_last_user_order_number(self):
        return self.get_text_from_element(OrdersPageLocators.LAST_USER_ORDER)

    @allure.step("Создание нового заказа")
    def create_new_order(self):
        self.drag_and_drop_element(MainPageLocators.BUN, MainPageLocators.ORDER_CART)
        self.click_on_element(MainPageLocators.CONFIRM_ORDER_BUTTON)
        self.wait_until_text_changes(OrdersPageLocators.MODAL_NEW_ORDER)
        order_number = self.get_text_from_element(OrdersPageLocators.MODAL_NEW_ORDER)
        return order_number

    @allure.step("Закрытие модального окна заказа")
    def close_modal_order(self):
        self.click_on_element(OrdersPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Получение значения каунтера «Выполнено за все время»")
    def get_order_total_counter(self):
        return self.get_text_from_element(OrdersPageLocators.TOTAL_ORDER_COUNTER)

    @allure.step("Получение значения каунтера «Выполнено за сегодня»")
    def get_order_daily_counter(self):
        return self.get_text_from_element(OrdersPageLocators.DAILY_ORDER_COUNTER)

    @allure.step("Получение заказов в статусе «В работе»")
    def get_order_in_work_status(self):
        return self.get_text_from_element(OrdersPageLocators.ORDER_IN_WORK)

    @allure.step('Ожидание появления номера заказа в блоке "В работе"')
    def wait_order_number_in_work_status(self, order_number):
        self.wait.until(lambda driver: order_number in self.get_order_in_work_status())
