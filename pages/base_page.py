from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 12
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def click_on_element(self, locator):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        return ActionChains(self.driver).move_to_element(element).click().perform()

    def click_on_button(self, locator):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        return ActionChains(self.driver).move_to_element(element).click().perform()

    def wait_text(self, locator, text):
        self.wait.until_not(
            expected_conditions.text_to_be_present_in_element_value(locator, text)
        )
        self.driver.find_element(*locator).text

    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def wait_overlay_disappear(self, locator):
        # self.wait.until(expected_conditions.invisibility_of_element_located(locator))
        try:
            try:
                self.wait.until(
                    expected_conditions.presence_of_element_located(locator)
                )
                self.wait.until(
                    expected_conditions.invisibility_of_element_located(locator)
                )
            except TimeoutException:
                return
        except TimeoutException:
            pass

    def wait_for_exact_url(self, expected_url):
        self.wait.until(expected_conditions.url_to_be(expected_url))

    def refresh_page(self):
        self.driver.refresh()

    def find_elements_with_wait(self, locator):
        return self.driver.find_elements(*locator)

    def drag_and_drop_element(self, locator_from, locator_to):
        self.find_element_with_wait(locator_from)
        self.find_element_with_wait(locator_to)
        element_from = self.driver.find_element(*locator_from)
        element_to = self.driver.find_element(*locator_to)
        self.driver.execute_script(
            """
                var source = arguments[0];
                var target = arguments[1];
                var evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragstart", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                source.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragenter", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                target.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragover", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                target.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("drop", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                target.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragend", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
                source.dispatchEvent(evt);
                """,
            element_from,
            element_to,
        )

    def wait_until_text_changes(self, locator):
        self.wait.until(lambda driver: driver.find_element(*locator).text != "9999")
