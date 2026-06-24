import allure
import pytest
from data import ProfilePageData


class TestProfilePage:

    @allure.title("Переход в личный кабинет с главной страницы")
    @pytest.mark.parametrize("login_user", ["profile"], indirect=True)
    def test_go_to_profile_page(self, login_user):
        elements = login_user.go_to_profile()
        assert len(elements) == 3

    @allure.title("Переход к истории заказов в личном кабинете")
    @pytest.mark.parametrize("login_user", ["profile"], indirect=True)
    def test_go_to_history_page(self, login_user):
        login_user.go_to_profile()
        login_user.go_to_odrers_history()
        assert (
            login_user.get_text_button_with_active_class()
            == ProfilePageData.ORDERS_HISTORY_BUTTON_TEXT
        )

    @allure.title("Выход из аккаунта пользователя")
    @pytest.mark.parametrize("login_user", ["profile"], indirect=True)
    def test_logout(self, login_user):
        login_user.go_to_profile()
        login_user.logout()
        assert login_user.get_text_login_page_header() == ProfilePageData.LOGIN_PAGE_HEADER
