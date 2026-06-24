import allure
import pytest
from data import OrdersPageData


class TestMainPage:
    @allure.title(
        "Проверка увеличения каунтера заказов «Выполнено за сегодня» при создании нового заказа"
    )
    @pytest.mark.parametrize("login_user", ["orders"], indirect=True)
    def test_daily_order_counter(self, login_user):
        login_user.go_to_orders_feed()
        old_counter = login_user.get_order_daily_counter()
        login_user.go_to_main_page()
        login_user.create_new_order()
        login_user.refresh_page()
        login_user.go_to_orders_feed()
        login_user.refresh_page()
        new_counter = login_user.get_order_daily_counter()
        assert new_counter > old_counter

    @allure.title("Проверка деталей заказа в модальном окне")
    def test_check_order_details(self, orders_page):
        orders_page.click_on_order()
        status = orders_page.check_order_status()
        assert status == OrdersPageData.MODAL_ORDER_STATUS_TEXT

    @allure.title("Проверка заказов пользователя на странице «Лента заказов»")
    @pytest.mark.parametrize("login_user", ["orders"], indirect=True)
    def test_check_user_order_on_orders_page(self, login_user, user_order):
        new_order_number = f"#0{user_order}"
        login_user.go_to_order_history()
        order_number = login_user.get_last_user_order_number()
        login_user.go_to_orders_feed()
        orders_number_list_feed = login_user.get_orders_number()
        order_number_feed = login_user.check_orders_number_value(
            order_number, orders_number_list_feed
        )
        assert len(order_number_feed) == 1 and new_order_number == order_number

    @allure.title(
        "Проверка увеличения каунтера заказов «Выполнено за всё время» при создании нового заказа"
    )
    @pytest.mark.parametrize("login_user", ["orders"], indirect=True)
    def test_total_order_counter(self, login_user):
        login_user.go_to_orders_feed()
        old_counter = login_user.get_order_total_counter()
        login_user.go_to_main_page()
        login_user.create_new_order()
        login_user.refresh_page()
        login_user.go_to_orders_feed()
        login_user.refresh_page()
        new_counter = login_user.get_order_total_counter()
        assert new_counter > old_counter

    @allure.title(
        "Проверка заказов в статусе «В работе» после оформления нового заказа"
    )
    @pytest.mark.parametrize("login_user", ["orders"], indirect=True)
    def test_daily_order_counter(self, login_user):
        new_order_number = login_user.create_new_order()
        login_user.refresh_page()
        login_user.go_to_orders_feed()
        login_user.wait_order_number_in_work_status(new_order_number)
        order_in_work = login_user.get_order_in_work_status()
        assert f"0{new_order_number}" in order_in_work
