import allure
import pytest
from data import MainPageData


class TestMainPage:
    @allure.title("Проверка перехода на главную страницу по клику на «Конструктор»")
    def test_go_to_main_page(self, main_page):
        main_page.click_on_orders_feed()
        main_page.click_on_constructor()
        header = main_page.get_header_text()
        assert header == MainPageData.CONSTRUCTOR_HEADER_TEXT

    @allure.title("Проверка перехода на страницу «Лента заказов")
    def test_go_to_order_feed_page(self, main_page):
        main_page.click_on_orders_feed()
        header = main_page.get_header_text()
        assert header == MainPageData.ORDER_FEED_HEADER_TEXT

    @allure.title("Проверка деталей ингредиента")
    @pytest.mark.parametrize(
        "locator, ingredient_name", MainPageData.DETAILS_MODAL_INGREDIENT_NAMES
    )
    def test_check_ingredient_details(self, main_page, locator, ingredient_name):
        main_page.open_ingredient_details(locator)
        header, ingred_name = main_page.ingredient_details()
        assert (
            header == MainPageData.DETAIL_MODAL_HEADER
            and ingred_name == ingredient_name
        )

    @allure.title("Проверка закрытия окна деталей кликом по крестику")
    def test_check_question_with_answer(self, main_page):
        main_page.open_bun_details()
        main_page.close_ingredient_details()
        element = main_page.check_close_ingredient_details()
        assert len(element) == 0

    @allure.title("Проверка увеличения каунтера при добавлении ингредиента в заказ")
    def test_check_order_counter(self, main_page):
        counter_old = main_page.counter_value()
        main_page.add_ingredient_to_order_cart()
        counter_new = main_page.counter_value()
        assert counter_old < counter_new

    @allure.title("Оформление заказа авторизованным пользователем")
    @pytest.mark.parametrize("login_user", ["main"], indirect=True)
    def test_confirm_order(self, login_user):
        login_user.add_ingredients_to_cart()
        login_user.confirm_order()
        text = login_user.check_confirm_order_modal()
        assert text == MainPageData.SUCCESS_CONFIRM_ORDER_TEXT
