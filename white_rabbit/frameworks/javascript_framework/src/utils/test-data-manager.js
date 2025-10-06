/**
 * NEO JavaScript Framework - Test Data Manager
 * Manages test data for nkiyashko.ru tests
 */

const { faker } = require('@faker-js/faker');

class TestDataManager {
  constructor() {
    this.validUsers = [
      { name: 'Иван Петров', email: 'ivan@example.com', telegram: '@ivan_petrov' },
      { name: 'Анна Смирнова', email: 'anna@test.ru', telegram: '@anna_smirnova' },
      { name: 'Тест Тестов', email: 'test@domain.com', telegram: '@test_user' }
    ];
    
    this.invalidUsers = [
      { name: '', email: 'invalid-email', telegram: '' },
      { name: '   ', email: '@domain.com', telegram: 'invalid' },
      { name: 'Test', email: 'user@', telegram: '' }
    ];
    
    this.xssPayloads = [
      "<script>alert('XSS')</script>",
      "<img src=x onerror=alert('XSS')>",
      "javascript:alert('XSS')",
      "<iframe src=javascript:alert('XSS')></iframe>"
    ];
  }
  
  getValidUser() {
    return this.validUsers[Math.floor(Math.random() * this.validUsers.length)];
  }
  
  getInvalidUser() {
    return this.invalidUsers[Math.floor(Math.random() * this.invalidUsers.length)];
  }
  
  getRandomValidUser() {
    return {
      name: faker.person.fullName(),
      email: faker.internet.email(),
      telegram: `@${faker.internet.userName()}`
    };
  }
  
  getXssPayload() {
    return this.xssPayloads[Math.floor(Math.random() * this.xssPayloads.length)];
  }
  
  getAllXssPayloads() {
    return this.xssPayloads;
  }
}

module.exports = { TestDataManager };
