/**
 * NEO JavaScript Framework - Locators for nkiyashko.ru
 * Generated based on automated analysis
 */

class NkiyashkoLocators {
  constructor(page) {
    this.page = page;
    this.url = 'https://nkiyashko.ru';
    
    // Form locators
    this.form = {
      offerForm: page.locator('#offer-form'),
      telegramIdInput: page.locator('#telegram_id'),
      commentTextarea: page.locator('#comment'),
      summaRange: page.locator('#summa'),
      submitButton: page.locator('button[type="submit"]')
    };
    
    // Navigation locators
    this.navigation = {
      menu: page.locator('.nav-menu'),
      aboutLink: page.locator('//a[contains(text(), "О себе")]'),
      experienceLink: page.locator('//a[contains(text(), "Опыт работы")]'),
      skillsLink: page.locator('//a[contains(text(), "Навыки")]'),
      educationLink: page.locator('//a[contains(text(), "Образование")]'),
      contactLink: page.locator('//a[contains(text(), "Контакты")]')
    };
    
    // Content locators
    this.content = {
      candidateName: page.locator('h1'),
      candidateTitle: page.locator('.candidate-title'),
      contactInfo: page.locator('.contact-info'),
      footer: page.locator('footer')
    };
    
    // Section locators
    this.sections = {
      about: page.locator('#about'),
      experience: page.locator('#experience'),
      skills: page.locator('#skills'),
      education: page.locator('#education'),
      contact: page.locator('#contact')
    };
    
    // Error locators
    this.errors = {
      validationError: page.locator('.error, .invalid, [aria-invalid="true"]'),
      formError: page.locator('.form-error'),
      fieldError: page.locator('.field-error')
    };
  }
}

module.exports = { NkiyashkoLocators };
