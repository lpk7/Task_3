from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//header[contains(@class, 'AppHeader_header__')]//p[text()='Конструктор']",
    )
    BUN = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerIngredients_ingredients__')]//p[text()='Краторная булка N-200i']",
    )
    SAUCE = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerIngredients_ingredients__')]//p[text()='Соус с шипами Антарианского плоскоходца']",
    )
    FILLING = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerIngredients_ingredients__')]//p[text()='Мини-салат Экзо-Плантаго']",
    )
    FILLING_2 = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerIngredients_ingredients__')]//p[text()='Говяжий метеорит (отбивная)']",
    )
    ORDERS_FEED_BUTTON = (
        By.XPATH,
        "//header[contains(@class, 'AppHeader_header__')]//p[text()='Лента Заказов']",
    )
    HEADER_DETAILS_MODAL = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened__')]//h2",
    )
    DETAILS_MODAL_INDREGIENT_NAME = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened__')]//p[contains(@class, 'text_type_main-medium')]",
    )
    CLOSE_BUTTON_DETAILS_MODAL = (
        By.XPATH,
        "//button[contains(@class, 'Modal_modal__close_modified_')]",
    )
    BUN_COUNTER = (
        By.XPATH,
        "//p[contains(@class, 'counter_counter__num_')]",
    )
    ORDER_CART = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    CONFIRM_ORDER_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Оформить заказ')]",
    )
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[contains(@class, 'text_type_main-large')]")
    SUCCESS_CONFIRM_ORDER = (
        By.XPATH,
        "//div[contains(@class, 'Modal_modal__textContainer')]/p[contains(@class, 'text_type_main-small')]",
    )
