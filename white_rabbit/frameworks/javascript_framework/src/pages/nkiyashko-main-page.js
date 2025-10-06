/**
 * NEO JavaScript Framework - Main Page Object for nkiyashko.ru
 * Generated based on automated analysis
 */

const { expect } = require('@playwright/test');

class NkiyashkoMainPage {
  constructor(page) {
    this.page = page;
    this.url = 'https://nkiyashko.ru';
    
    // Locators based on analysis
    this.offerForm = page.locator('#offer-form');
    this.telegramIdInput = page.locator('#telegram_id');
    this.commentTextarea = page.locator('#comment');
    this.summaRange = page.locator('#summa');
    this.submitButton = page.locator('button[type="submit"]');
    
    // Navigation locators
    this.navigationMenu = page.locator('.nav-menu');
    this.aboutLink = page.locator('//a[contains(text(), "О себе")]');
    this.experienceLink = page.locator('//a[contains(text(), "Опыт работы")]');
    this.skillsLink = page.locator('//a[contains(text(), "Навыки")]');
    this.educationLink = page.locator('//a[contains(text(), "Образование")]');
    this.contactLink = page.locator('//a[contains(text(), "Контакты")]');
    
    // Content locators
    this.candidateName = page.locator('h1');
    this.candidateTitle = page.locator('.candidate-title');
    this.contactInfo = page.locator('.contact-info');
    this.footer = page.locator('footer');
    
    // Section locators
    this.aboutSection = page.locator('#about');
    this.experienceSection = page.locator('#experience');
    this.skillsSection = page.locator('#skills');
    this.educationSection = page.locator('#education');
    this.contactSection = page.locator('#contact');
  }
  
  async open() {
    await this.page.goto(this.url);
    await this.page.waitForLoadState('domcontentloaded');
  }
  
  async getCandidateName() {
    return await this.candidateName.textContent();
  }
  
  async getCandidateTitle() {
    try {
      return await this.candidateTitle.textContent();
    } catch {
      return '';
    }
  }
  
  async navigateToSection(sectionName) {
    const sectionLinks = {
      'about': this.aboutLink,
      'experience': this.experienceLink,
      'skills': this.skillsLink,
      'education': this.educationLink,
      'contact': this.contactLink
    };
    
    if (sectionLinks[sectionName]) {
      await sectionLinks[sectionName].click();
      await this.page.waitForTimeout(500); // Wait for smooth scroll
    }
  }
  
  async fillContactForm(telegramId, comment, summa = null) {
    // Clear and fill telegram ID
    await this.telegramIdInput.clear();
    await this.telegramIdInput.fill(telegramId);
    
    // Clear and fill comment
    await this.commentTextarea.clear();
    await this.commentTextarea.fill(comment);
    
    // Set summa if provided
    if (summa !== null) {
      await this.summaRange.fill(summa.toString());
    }
  }
  
  async submitContactForm() {
    await this.submitButton.click();
  }
  
  async getFormValidationErrors() {
    const errors = [];
    try {
      const errorElements = this.page.locator('.error, .invalid, [aria-invalid="true"]');
      const count = await errorElements.count();
      for (let i = 0; i < count; i++) {
        const text = await errorElements.nth(i).textContent();
        if (text) errors.push(text);
      }
    } catch (error) {
      // Ignore errors
    }
    return errors;
  }
  
  async isFormVisible() {
    try {
      return await this.offerForm.isVisible();
    } catch {
      return false;
    }
  }
  
  async getPageTitle() {
    return await this.page.title();
  }
  
  async scrollToSection(sectionName) {
    const sectionIds = {
      'about': 'about',
      'experience': 'experience',
      'skills': 'skills',
      'education': 'education',
      'contact': 'contact'
    };
    
    if (sectionIds[sectionName]) {
      const section = this.page.locator(`#${sectionIds[sectionName]}`);
      await section.scrollIntoViewIfNeeded();
    }
  }
  
  async getAllLinks() {
    const links = this.page.locator('a');
    const count = await links.count();
    const hrefs = [];
    for (let i = 0; i < count; i++) {
      const href = await links.nth(i).getAttribute('href');
      if (href) hrefs.push(href);
    }
    return hrefs;
  }
  
  async getFormData() {
    return {
      telegramId: await this.telegramIdInput.inputValue(),
      comment: await this.commentTextarea.inputValue(),
      summa: await this.summaRange.inputValue()
    };
  }
}

module.exports = { NkiyashkoMainPage };
