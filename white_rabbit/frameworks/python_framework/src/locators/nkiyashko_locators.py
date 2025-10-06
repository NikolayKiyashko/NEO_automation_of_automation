"""
NEO Python Framework - Locators for nkiyashko.ru
Generated based on automated analysis
"""

from selenium.webdriver.common.by import By


class NkiyashkoLocators:
    """Locators for nkiyashko.ru elements"""
    
    # Page URL
    URL = "https://nkiyashko.ru"
    
    # Form locators
    class Form:
        OFFER_FORM = (By.ID, "offer-form")
        TELEGRAM_ID_INPUT = (By.ID, "telegram_id")
        COMMENT_TEXTAREA = (By.ID, "comment")
        SUMMA_RANGE = (By.ID, "summa")
        SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    
    # Navigation locators
    class Navigation:
        MENU = (By.CSS_SELECTOR, ".nav-menu")
        ABOUT_LINK = (By.XPATH, "//a[contains(text(), 'О себе')]")
        EXPERIENCE_LINK = (By.XPATH, "//a[contains(text(), 'Опыт работы')]")
        SKILLS_LINK = (By.XPATH, "//a[contains(text(), 'Навыки')]")
        EDUCATION_LINK = (By.XPATH, "//a[contains(text(), 'Образование')]")
        CONTACT_LINK = (By.XPATH, "//a[contains(text(), 'Контакты')]")
    
    # Content locators
    class Content:
        CANDIDATE_NAME = (By.TAG_NAME, "h1")
        CANDIDATE_TITLE = (By.CSS_SELECTOR, ".candidate-title")
        CONTACT_INFO = (By.CSS_SELECTOR, ".contact-info")
        FOOTER = (By.TAG_NAME, "footer")
    
    # Section locators
    class Sections:
        ABOUT = (By.ID, "about")
        EXPERIENCE = (By.ID, "experience")
        SKILLS = (By.ID, "skills")
        EDUCATION = (By.ID, "education")
        CONTACT = (By.ID, "contact")
    
    # Error locators
    class Errors:
        VALIDATION_ERROR = (By.CSS_SELECTOR, ".error, .invalid, [aria-invalid='true']")
        FORM_ERROR = (By.CSS_SELECTOR, ".form-error")
        FIELD_ERROR = (By.CSS_SELECTOR, ".field-error")
