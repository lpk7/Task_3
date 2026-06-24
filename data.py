from locators.main_page_locators import MainPageLocators


class Browser:
    DRIVER_NAME = ""


class UserData:
    REGISTERED_USER = {"email": "burger@gmail1.com", "password": "123456"}


class ProfilePageData:
    ORDERS_HISTORY_BUTTON_TEXT = "История заказов"
    LOGIN_PAGE_HEADER = "Вход"


class RestorePassworPageData:
    EXPECTED_CLASS_FOCUSED = {}
    RESTORE_HEADER = "Восстановление пароля"
    SEND_RESTORE_BUTTON = "Восстановить"
    CONFIRM_RESTORE_BUTTON = "Сохранить"


class MainPageData:
    CONSTRUCTOR_HEADER_TEXT = "Соберите бургер"
    ORDER_FEED_HEADER_TEXT = "Лента заказов"
    DETAIL_MODAL_HEADER = "Детали ингредиента"
    DETAILS_MODAL_INGREDIENT_NAMES = [
        (MainPageLocators.BUN, "Краторная булка N-200i"),
        (MainPageLocators.SAUCE, "Соус с шипами Антарианского плоскоходца"),
        (MainPageLocators.FILLING, "Мини-салат Экзо-Плантаго"),
        (MainPageLocators.FILLING_2, "Говяжий метеорит (отбивная)"),
    ]
    SUCCESS_CONFIRM_ORDER_TEXT = "Ваш заказ начали готовить"


class OrdersPageData:
    MODAL_ORDER_STATUS_TEXT = "Выполнен"


class IngregientsData:
    INGREDIENT_LIST = {
        "ingredients": [
            "691577430cc94f001a65b859",
            "691577430cc94f001a65b862",
            "691577430cc94f001a65b864",
            "691577430cc94f001a65b85b",
        ]
    }
