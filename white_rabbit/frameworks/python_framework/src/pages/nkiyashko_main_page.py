"""
NEO Python Framework - Main Page Object for nkiyashko.ru
Generated based on automated analysis
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
try:
    from .base_page import BasePage
except ImportError:
    # Fallback for when base_page is not available
    class BasePage:
        def __init__(self, driver):
            self.driver = driver
            self.wait = None

        def wait_for_page_load(self):
            pass


class NkiyashkoMainPage(BasePage):
    """Main page object for nkiyashko.ru"""

    # URL
    URL = "https://nkiyashko.ru"

    # Locators based on analysis
    # Form locators
    OFFER_FORM = (By.ID, "offer-form")
    TELEGRAM_ID_INPUT = (By.ID, "telegram_id")
    COMMENT_TEXTAREA = (By.ID, "comment")
    SUMMA_RANGE = (By.ID, "summa")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    # Navigation locators
    NAVIGATION_MENU = (By.CSS_SELECTOR, ".nav-menu")
    ABOUT_LINK = (By.XPATH, "//a[contains(text(), 'О себе')]")
    EXPERIENCE_LINK = (By.XPATH, "//a[contains(text(), 'Опыт работы')]")
    SKILLS_LINK = (By.XPATH, "//a[contains(text(), 'Навыки')]")
    EDUCATION_LINK = (By.XPATH, "//a[contains(text(), 'Образование')]")
    CONTACT_LINK = (By.XPATH, "//a[contains(text(), 'Контакты')]")

    # Content locators
    CANDIDATE_NAME = (By.TAG_NAME, "h1")
    CANDIDATE_TITLE = (By.CSS_SELECTOR, ".candidate-title")
    CONTACT_INFO = (By.CSS_SELECTOR, ".contact-info")
    FOOTER = (By.TAG_NAME, "footer")

    # Section locators
    ABOUT_SECTION = (By.ID, "about")
    EXPERIENCE_SECTION = (By.ID, "experience")
    SKILLS_SECTION = (By.ID, "skills")
    EDUCATION_SECTION = (By.ID, "education")
    CONTACT_SECTION = (By.ID, "contact")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        """Open the main page"""
        self.driver.get(self.URL)
        self.wait_for_page_load()

    def get_candidate_name(self):
        """Get candidate name"""
        return self.wait.until(EC.visibility_of_element_located(self.CANDIDATE_NAME)).text

    def get_candidate_title(self):
        """Get candidate title"""
        try:
            return self.wait.until(EC.visibility_of_element_located(self.CANDIDATE_TITLE)).text
        except:
            return ""

    def navigate_to_section(self, section_name):
        """Navigate to specific section"""
        section_links = {
            "about": self.ABOUT_LINK,
            "experience": self.EXPERIENCE_LINK,
            "skills": self.SKILLS_LINK,
            "education": self.EDUCATION_LINK,
            "contact": self.CONTACT_LINK
        }

        if section_name in section_links:
            link = self.wait.until(EC.element_to_be_clickable(section_links[section_name]))
            link.click()
            self.wait.until(EC.presence_of_element_located(section_links[section_name]))

    def fill_contact_form(self, telegram_id, comment, summa=None):
        """Fill the contact form"""
        # Clear and fill telegram ID
        telegram_input = self.wait.until(EC.visibility_of_element_located(self.TELEGRAM_ID_INPUT))
        telegram_input.clear()
        telegram_input.send_keys(telegram_id)

        # Clear and fill comment
        comment_textarea = self.wait.until(EC.visibility_of_element_located(self.COMMENT_TEXTAREA))
        comment_textarea.clear()
        comment_textarea.send_keys(comment)

        # Set summa if provided
        if summa is not None:
            summa_range = self.wait.until(EC.visibility_of_element_located(self.SUMMA_RANGE))
            self.driver.execute_script(f"arguments[0].value = {summa};", summa_range)

    def submit_contact_form(self):
        """Submit the contact form"""
        submit_btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON))
        submit_btn.click()

    def get_form_validation_errors(self):
        """Get form validation errors"""
        errors = []
        try:
            # Look for common error indicators
            error_elements = self.driver.find_elements(By.CSS_SELECTOR, ".error, .invalid, [aria-invalid='true']")
            for element in error_elements:
                if element.is_displayed():
                    errors.append(element.text)
        except:
            pass
        return errors

    def is_form_visible(self):
        """Check if contact form is visible"""
        try:
            form = self.wait.until(EC.visibility_of_element_located(self.OFFER_FORM))
            return form.is_displayed()
        except:
            return False

    def get_page_title(self):
        """Get page title"""
        return self.driver.title

    def scroll_to_section(self, section_name):
        """Scroll to specific section"""
        section_ids = {
            "about": "about",
            "experience": "experience",
            "skills": "skills",
            "education": "education",
            "contact": "contact"
        }

        if section_name in section_ids:
            section = self.driver.find_element(By.ID, section_ids[section_name])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", section)

    def get_all_links(self):
        """Get all links on the page"""
        links = self.driver.find_elements(By.TAG_NAME, "a")
        return [link.get_attribute("href") for link in links if link.get_attribute("href")]

    def get_form_data(self):
        """Get current form data"""
        return {
            "telegram_id": self.driver.find_element(*self.TELEGRAM_ID_INPUT).get_attribute("value"),
            "comment": self.driver.find_element(*self.COMMENT_TEXTAREA).get_attribute("value"),
            "summa": self.driver.find_element(*self.SUMMA_RANGE).get_attribute("value")
        }
