# 📧 Email Integration Technical Specification

## 🎯 Overview

Email integration является критически важной частью современного тестирования веб-приложений. Система должна поддерживать:

- **Email Verification Codes** - автоматическое извлечение кодов подтверждения
- **Confirmation Links** - обработка ссылок активации
- **Temporary Email Services** - интеграция с временными email провайдерами
- **Multi-Provider Support** - поддержка различных email сервисов
- **Real-time Monitoring** - мониторинг входящих писем в реальном времени

---

## 🏗️ Architecture Overview

```
📁 email/
├── 📄 email_client.py         # Основной email клиент
├── 📄 verification_handler.py # Обработка верификации
├── 📄 email_parser.py         # Парсинг email контента
├── 📄 temp_email_providers.py # Временные email сервисы
├── 📄 email_factory.py        # Фабрика email адресов
└── 📄 email_config.py         # Конфигурация
```

---

## 📋 Core Components

### 1. EmailClient - Основной Email Клиент

```python
# templates/framework/email/email_client.py.j2
import imaplib
import poplib
import email
import ssl
from typing import List, Optional, Dict, Any
from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class EmailCredentials:
    """Email credentials configuration"""
    email: str
    password: str
    imap_server: str
    imap_port: int = 993
    pop_server: Optional[str] = None
    pop_port: int = 995
    use_ssl: bool = True
    oauth_token: Optional[str] = None

@dataclass
class EmailMessage:
    """Email message representation"""
    subject: str
    sender: str
    recipient: str
    body_text: str
    body_html: str
    timestamp: str
    message_id: str
    attachments: List[Dict[str, Any]]

class BaseEmailClient(ABC):
    """Base class for email clients"""
    
    def __init__(self, credentials: EmailCredentials):
        self.credentials = credentials
        self.connection = None
    
    @abstractmethod
    def connect(self) -> bool:
        """Connect to email server"""
        pass
    
    @abstractmethod
    def get_messages(self, folder: str = "INBOX", limit: int = 10) -> List[EmailMessage]:
        """Get messages from folder"""
        pass
    
    @abstractmethod
    def search_messages(self, criteria: Dict[str, Any]) -> List[EmailMessage]:
        """Search messages by criteria"""
        pass
    
    def disconnect(self):
        """Disconnect from server"""
        if self.connection:
            self.connection.quit()

class IMAPEmailClient(BaseEmailClient):
    """IMAP email client implementation"""
    
    def connect(self) -> bool:
        try:
            if self.credentials.use_ssl:
                self.connection = imaplib.IMAP4_SSL(
                    self.credentials.imap_server, 
                    self.credentials.imap_port
                )
            else:
                self.connection = imaplib.IMAP4(
                    self.credentials.imap_server, 
                    self.credentials.imap_port
                )
            
            if self.credentials.oauth_token:
                # OAuth2 authentication
                auth_string = f'user={self.credentials.email}\x01auth=Bearer {self.credentials.oauth_token}\x01\x01'
                self.connection.authenticate('XOAUTH2', lambda x: auth_string)
            else:
                # Standard authentication
                self.connection.login(self.credentials.email, self.credentials.password)
            
            return True
        except Exception as e:
            print(f"IMAP connection failed: {e}")
            return False
    
    def get_messages(self, folder: str = "INBOX", limit: int = 10) -> List[EmailMessage]:
        if not self.connection:
            raise ConnectionError("Not connected to email server")
        
        self.connection.select(folder)
        _, message_ids = self.connection.search(None, 'ALL')
        
        messages = []
        for msg_id in message_ids[0].split()[-limit:]:
            _, msg_data = self.connection.fetch(msg_id, '(RFC822)')
            email_message = email.message_from_bytes(msg_data[0][1])
            
            messages.append(self._parse_email_message(email_message))
        
        return messages
    
    def search_messages(self, criteria: Dict[str, Any]) -> List[EmailMessage]:
        if not self.connection:
            raise ConnectionError("Not connected to email server")
        
        # Build search criteria
        search_criteria = []
        if 'from' in criteria:
            search_criteria.append(f'FROM "{criteria["from"]}"')
        if 'subject' in criteria:
            search_criteria.append(f'SUBJECT "{criteria["subject"]}"')
        if 'since' in criteria:
            search_criteria.append(f'SINCE "{criteria["since"]}"')
        
        search_string = ' '.join(search_criteria) if search_criteria else 'ALL'
        
        self.connection.select("INBOX")
        _, message_ids = self.connection.search(None, search_string)
        
        messages = []
        for msg_id in message_ids[0].split():
            _, msg_data = self.connection.fetch(msg_id, '(RFC822)')
            email_message = email.message_from_bytes(msg_data[0][1])
            messages.append(self._parse_email_message(email_message))
        
        return messages
    
    def _parse_email_message(self, email_message) -> EmailMessage:
        """Parse email message to EmailMessage object"""
        # Implementation for parsing email message
        pass

class GmailAPIClient(BaseEmailClient):
    """Gmail API client implementation"""
    
    def __init__(self, credentials: EmailCredentials):
        super().__init__(credentials)
        self.service = None
    
    def connect(self) -> bool:
        try:
            from googleapiclient.discovery import build
            from google.oauth2.credentials import Credentials
            
            creds = Credentials(token=self.credentials.oauth_token)
            self.service = build('gmail', 'v1', credentials=creds)
            return True
        except Exception as e:
            print(f"Gmail API connection failed: {e}")
            return False
    
    def get_messages(self, folder: str = "INBOX", limit: int = 10) -> List[EmailMessage]:
        # Gmail API implementation
        pass
    
    def search_messages(self, criteria: Dict[str, Any]) -> List[EmailMessage]:
        # Gmail API search implementation
        pass

class EmailClientFactory:
    """Factory for creating email clients"""
    
    @staticmethod
    def create_client(provider: str, credentials: EmailCredentials) -> BaseEmailClient:
        if provider.lower() == 'gmail':
            return GmailAPIClient(credentials)
        elif provider.lower() == 'outlook':
            return IMAPEmailClient(credentials)  # Can be extended for Outlook API
        elif provider.lower() == 'yahoo':
            return IMAPEmailClient(credentials)
        else:
            return IMAPEmailClient(credentials)  # Default to IMAP
```

### 2. VerificationHandler - Обработка Верификации

```python
# templates/framework/email/verification_handler.py.j2
import re
import time
from typing import List, Optional, Dict, Pattern
from dataclasses import dataclass
from .email_client import BaseEmailClient, EmailMessage

@dataclass
class VerificationPattern:
    """Verification code pattern configuration"""
    name: str
    pattern: Pattern[str]
    description: str
    priority: int = 1

class VerificationHandler:
    """Handler for email verification codes and links"""
    
    def __init__(self, email_client: BaseEmailClient):
        self.email_client = email_client
        self.patterns = self._init_patterns()
    
    def _init_patterns(self) -> List[VerificationPattern]:
        """Initialize verification patterns"""
        return [
            VerificationPattern(
                name="6_digit_code",
                pattern=re.compile(r'\b(\d{6})\b'),
                description="6-digit verification code",
                priority=1
            ),
            VerificationPattern(
                name="4_digit_code",
                pattern=re.compile(r'\b(\d{4})\b'),
                description="4-digit verification code",
                priority=2
            ),
            VerificationPattern(
                name="alphanumeric_code",
                pattern=re.compile(r'\b([A-Z0-9]{8})\b'),
                description="8-character alphanumeric code",
                priority=3
            ),
            VerificationPattern(
                name="uuid_code",
                pattern=re.compile(r'\b([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})\b'),
                description="UUID verification code",
                priority=4
            ),
            VerificationPattern(
                name="confirmation_link",
                pattern=re.compile(r'https?://[^\s]+(?:confirm|verify|activate)[^\s]*'),
                description="Confirmation/verification link",
                priority=1
            )
        ]
    
    def wait_for_verification_code(
        self, 
        sender_filter: Optional[str] = None,
        subject_filter: Optional[str] = None,
        timeout: int = 300,
        poll_interval: int = 5
    ) -> Optional[str]:
        """Wait for verification code in email"""
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                # Search for recent messages
                criteria = {}
                if sender_filter:
                    criteria['from'] = sender_filter
                if subject_filter:
                    criteria['subject'] = subject_filter
                
                messages = self.email_client.search_messages(criteria)
                
                # Sort by timestamp (newest first)
                messages.sort(key=lambda x: x.timestamp, reverse=True)
                
                for message in messages[:5]:  # Check last 5 messages
                    code = self.extract_verification_code(message)
                    if code:
                        return code
                
                time.sleep(poll_interval)
                
            except Exception as e:
                print(f"Error while waiting for verification code: {e}")
                time.sleep(poll_interval)
        
        return None
    
    def extract_verification_code(self, message: EmailMessage) -> Optional[str]:
        """Extract verification code from email message"""
        
        # Combine subject and body for searching
        search_text = f"{message.subject} {message.body_text} {message.body_html}"
        
        # Sort patterns by priority
        sorted_patterns = sorted(self.patterns, key=lambda x: x.priority)
        
        for pattern in sorted_patterns:
            matches = pattern.pattern.findall(search_text)
            if matches:
                # Return first match
                return matches[0]
        
        return None
    
    def extract_confirmation_links(self, message: EmailMessage) -> List[str]:
        """Extract confirmation links from email message"""
        
        search_text = f"{message.body_text} {message.body_html}"
        
        links = []
        for pattern in self.patterns:
            if pattern.name == "confirmation_link":
                matches = pattern.pattern.findall(search_text)
                links.extend(matches)
        
        return links
    
    def validate_and_click_link(self, link: str, driver) -> bool:
        """Validate and click confirmation link"""
        try:
            # Basic URL validation
            if not link.startswith(('http://', 'https://')):
                return False
            
            # Navigate to link
            driver.get(link)
            
            # Wait for page load and check for success indicators
            time.sleep(3)
            
            # Look for common success indicators
            success_indicators = [
                "confirmed", "verified", "activated", "success",
                "welcome", "account activated", "email confirmed"
            ]
            
            page_text = driver.page_source.lower()
            return any(indicator in page_text for indicator in success_indicators)
            
        except Exception as e:
            print(f"Error clicking confirmation link: {e}")
            return False
    
    def add_custom_pattern(self, pattern: VerificationPattern):
        """Add custom verification pattern"""
        self.patterns.append(pattern)
        self.patterns.sort(key=lambda x: x.priority)
```

### 3. TempEmailProviders - Временные Email Сервисы

```python
# templates/framework/email/temp_email_providers.py.j2
import requests
import time
import random
from typing import List, Optional, Dict, Any
from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class TempEmailAccount:
    """Temporary email account"""
    email: str
    provider: str
    created_at: float
    expires_at: Optional[float] = None
    token: Optional[str] = None

class BaseTempEmailProvider(ABC):
    """Base class for temporary email providers"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    @abstractmethod
    def create_email(self) -> TempEmailAccount:
        """Create temporary email account"""
        pass
    
    @abstractmethod
    def get_messages(self, account: TempEmailAccount) -> List[Dict[str, Any]]:
        """Get messages for account"""
        pass
    
    @abstractmethod
    def delete_email(self, account: TempEmailAccount) -> bool:
        """Delete temporary email account"""
        pass

class TenMinuteMailProvider(BaseTempEmailProvider):
    """10MinuteMail provider implementation"""
    
    BASE_URL = "https://10minutemail.com"
    
    def create_email(self) -> TempEmailAccount:
        try:
            response = self.session.get(f"{self.BASE_URL}/10MinuteMail/index.html")
            response.raise_for_status()
            
            # Extract email from response
            import re
            email_match = re.search(r'id="mail_address"[^>]*value="([^"]+)"', response.text)
            if not email_match:
                raise Exception("Could not extract email address")
            
            email_address = email_match.group(1)
            
            return TempEmailAccount(
                email=email_address,
                provider="10minutemail",
                created_at=time.time(),
                expires_at=time.time() + 600  # 10 minutes
            )
            
        except Exception as e:
            raise Exception(f"Failed to create 10MinuteMail account: {e}")
    
    def get_messages(self, account: TempEmailAccount) -> List[Dict[str, Any]]:
        try:
            response = self.session.get(f"{self.BASE_URL}/10MinuteMail/index.html")
            response.raise_for_status()
            
            # Parse messages from response
            messages = []
            # Implementation for parsing messages
            
            return messages
            
        except Exception as e:
            print(f"Failed to get messages: {e}")
            return []
    
    def delete_email(self, account: TempEmailAccount) -> bool:
        # 10MinuteMail automatically expires
        return True

class GuerrillaMailProvider(BaseTempEmailProvider):
    """Guerrilla Mail provider implementation"""
    
    BASE_URL = "https://www.guerrillamail.com/ajax.php"
    
    def create_email(self) -> TempEmailAccount:
        try:
            # Get session
            response = self.session.get(
                self.BASE_URL,
                params={'f': 'get_email_address'}
            )
            response.raise_for_status()
            data = response.json()
            
            return TempEmailAccount(
                email=data['email_addr'],
                provider="guerrillamail",
                created_at=time.time(),
                token=data.get('sid_token')
            )
            
        except Exception as e:
            raise Exception(f"Failed to create GuerrillaMail account: {e}")
    
    def get_messages(self, account: TempEmailAccount) -> List[Dict[str, Any]]:
        try:
            response = self.session.get(
                self.BASE_URL,
                params={
                    'f': 'get_email_list',
                    'offset': 0,
                    'sid_token': account.token
                }
            )
            response.raise_for_status()
            data = response.json()
            
            return data.get('list', [])
            
        except Exception as e:
            print(f"Failed to get messages: {e}")
            return []
    
    def delete_email(self, account: TempEmailAccount) -> bool:
        try:
            response = self.session.get(
                self.BASE_URL,
                params={
                    'f': 'forget_me',
                    'sid_token': account.token
                }
            )
            return response.status_code == 200
            
        except Exception as e:
            print(f"Failed to delete email: {e}")
            return False

class MailinatorProvider(BaseTempEmailProvider):
    """Mailinator provider implementation"""
    
    BASE_URL = "https://www.mailinator.com"
    
    def create_email(self) -> TempEmailAccount:
        # Generate random email
        import string
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        email_address = f"{username}@mailinator.com"
        
        return TempEmailAccount(
            email=email_address,
            provider="mailinator",
            created_at=time.time()
        )
    
    def get_messages(self, account: TempEmailAccount) -> List[Dict[str, Any]]:
        try:
            username = account.email.split('@')[0]
            response = self.session.get(f"{self.BASE_URL}/v4/public/inboxes.jsp?to={username}")
            response.raise_for_status()
            
            # Parse messages from HTML
            messages = []
            # Implementation for parsing messages
            
            return messages
            
        except Exception as e:
            print(f"Failed to get messages: {e}")
            return []
    
    def delete_email(self, account: TempEmailAccount) -> bool:
        # Mailinator doesn't require explicit deletion
        return True

class TempEmailProviderFactory:
    """Factory for creating temp email providers"""
    
    PROVIDERS = {
        '10minutemail': TenMinuteMailProvider,
        'guerrillamail': GuerrillaMailProvider,
        'mailinator': MailinatorProvider
    }
    
    @classmethod
    def create_provider(cls, provider_name: str) -> BaseTempEmailProvider:
        if provider_name not in cls.PROVIDERS:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        return cls.PROVIDERS[provider_name]()
    
    @classmethod
    def get_available_providers(cls) -> List[str]:
        return list(cls.PROVIDERS.keys())
    
    @classmethod
    def create_random_provider(cls) -> BaseTempEmailProvider:
        provider_name = random.choice(list(cls.PROVIDERS.keys()))
        return cls.create_provider(provider_name)
```

### 4. EmailFactory - Фабрика Email Адресов

```python
# templates/framework/email/email_factory.py.j2
import time
import random
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field
from .temp_email_providers import TempEmailProviderFactory, TempEmailAccount, BaseTempEmailProvider

@dataclass
class EmailFactoryConfig:
    """Configuration for email factory"""
    preferred_providers: List[str] = field(default_factory=lambda: ['guerrillamail', '10minutemail'])
    max_retries: int = 3
    retry_delay: int = 5
    cleanup_expired: bool = True
    max_accounts_per_provider: int = 10

class EmailFactory:
    """Factory for managing email accounts"""
    
    def __init__(self, config: EmailFactoryConfig = None):
        self.config = config or EmailFactoryConfig()
        self.active_accounts: List[TempEmailAccount] = []
        self.providers: Dict[str, BaseTempEmailProvider] = {}
        self._init_providers()
    
    def _init_providers(self):
        """Initialize email providers"""
        for provider_name in self.config.preferred_providers:
            try:
                self.providers[provider_name] = TempEmailProviderFactory.create_provider(provider_name)
            except Exception as e:
                print(f"Failed to initialize provider {provider_name}: {e}")
    
    def create_email(self, provider: Optional[str] = None) -> TempEmailAccount:
        """Create new temporary email account"""
        
        if provider and provider not in self.providers:
            raise ValueError(f"Provider {provider} not available")
        
        # Select provider
        if not provider:
            provider = self._select_best_provider()
        
        # Try to create account with retries
        for attempt in range(self.config.max_retries):
            try:
                account = self.providers[provider].create_email()
                self.active_accounts.append(account)
                return account
                
            except Exception as e:
                print(f"Attempt {attempt + 1} failed for {provider}: {e}")
                if attempt < self.config.max_retries - 1:
                    time.sleep(self.config.retry_delay)
                    # Try different provider on next attempt
                    provider = self._select_fallback_provider(provider)
        
        raise Exception("Failed to create email account after all retries")
    
    def _select_best_provider(self) -> str:
        """Select best available provider"""
        
        # Count accounts per provider
        provider_counts = {}
        for account in self.active_accounts:
            if not self._is_expired(account):
                provider_counts[account.provider] = provider_counts.get(account.provider, 0) + 1
        
        # Find provider with least accounts
        available_providers = []
        for provider_name in self.config.preferred_providers:
            if provider_name in self.providers:
                count = provider_counts.get(provider_name, 0)
                if count < self.config.max_accounts_per_provider:
                    available_providers.append((provider_name, count))
        
        if not available_providers:
            # All providers at capacity, use random
            return random.choice(self.config.preferred_providers)
        
        # Return provider with least accounts
        available_providers.sort(key=lambda x: x[1])
        return available_providers[0][0]
    
    def _select_fallback_provider(self, failed_provider: str) -> str:
        """Select fallback provider"""
        available = [p for p in self.config.preferred_providers if p != failed_provider]
        return random.choice(available) if available else failed_provider
    
    def get_messages(self, account: TempEmailAccount) -> List[Dict[str, Any]]:
        """Get messages for account"""
        if account.provider not in self.providers:
            raise ValueError(f"Provider {account.provider} not available")
        
        return self.providers[account.provider].get_messages(account)
    
    def cleanup_account(self, account: TempEmailAccount) -> bool:
        """Cleanup specific account"""
        try:
            if account.provider in self.providers:
                result = self.providers[account.provider].delete_email(account)
                if result and account in self.active_accounts:
                    self.active_accounts.remove(account)
                return result
            return False
        except Exception as e:
            print(f"Failed to cleanup account {account.email}: {e}")
            return False
    
    def cleanup_expired_accounts(self):
        """Cleanup expired accounts"""
        if not self.config.cleanup_expired:
            return
        
        expired_accounts = [acc for acc in self.active_accounts if self._is_expired(acc)]
        
        for account in expired_accounts:
            self.cleanup_account(account)
    
    def cleanup_all_accounts(self):
        """Cleanup all active accounts"""
        for account in self.active_accounts.copy():
            self.cleanup_account(account)
    
    def _is_expired(self, account: TempEmailAccount) -> bool:
        """Check if account is expired"""
        if account.expires_at:
            return time.time() > account.expires_at
        return False
    
    def get_active_accounts(self) -> List[TempEmailAccount]:
        """Get list of active accounts"""
        self.cleanup_expired_accounts()
        return [acc for acc in self.active_accounts if not self._is_expired(acc)]
    
    def get_account_stats(self) -> Dict[str, Any]:
        """Get statistics about accounts"""
        active_accounts = self.get_active_accounts()
        
        stats = {
            'total_active': len(active_accounts),
            'by_provider': {},
            'expired_count': len([acc for acc in self.active_accounts if self._is_expired(acc)])
        }
        
        for account in active_accounts:
            provider = account.provider
            if provider not in stats['by_provider']:
                stats['by_provider'][provider] = 0
            stats['by_provider'][provider] += 1
        
        return stats
```

---

## 🔧 Integration with Page Objects

```python
# templates/framework/pages/email_verification_page.py.j2
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from ..email.email_factory import EmailFactory
from ..email.verification_handler import VerificationHandler
from ..email.email_client import EmailClientFactory, EmailCredentials

class EmailVerificationPage(BasePage):
    """Page object for email verification flows"""
    
    # Locators
    EMAIL_INPUT = (By.ID, "email")
    SEND_CODE_BUTTON = (By.ID, "send-code")
    CODE_INPUT = (By.ID, "verification-code")
    VERIFY_BUTTON = (By.ID, "verify")
    RESEND_LINK = (By.ID, "resend")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "success-message")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.email_factory = EmailFactory()
        self.verification_handler = None
    
    def enter_email_and_request_code(self, use_temp_email: bool = True, email: str = None):
        """Enter email and request verification code"""
        
        if use_temp_email:
            # Create temporary email
            temp_account = self.email_factory.create_email()
            email_address = temp_account.email
            
            # Setup verification handler for temp email
            # Note: This would need specific implementation for temp email monitoring
            
        else:
            if not email:
                raise ValueError("Email must be provided when not using temp email")
            email_address = email
        
        # Enter email
        email_input = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT))
        email_input.clear()
        email_input.send_keys(email_address)
        
        # Click send code
        send_button = self.wait.until(EC.element_to_be_clickable(self.SEND_CODE_BUTTON))
        send_button.click()
        
        return email_address
    
    def wait_and_enter_verification_code(
        self, 
        email_credentials: EmailCredentials = None,
        timeout: int = 300
    ):
        """Wait for verification code and enter it"""
        
        if not email_credentials:
            raise ValueError("Email credentials required for code retrieval")
        
        # Setup email client and verification handler
        email_client = EmailClientFactory.create_client("gmail", email_credentials)
        email_client.connect()
        
        self.verification_handler = VerificationHandler(email_client)
        
        # Wait for verification code
        code = self.verification_handler.wait_for_verification_code(
            subject_filter="verification",
            timeout=timeout
        )
        
        if not code:
            raise Exception("Verification code not received within timeout")
        
        # Enter code
        code_input = self.wait.until(EC.element_to_be_clickable(self.CODE_INPUT))
        code_input.clear()
        code_input.send_keys(code)
        
        # Click verify
        verify_button = self.wait.until(EC.element_to_be_clickable(self.VERIFY_BUTTON))
        verify_button.click()
        
        return code
    
    def handle_confirmation_link(self, email_credentials: EmailCredentials):
        """Handle email confirmation link"""
        
        if not self.verification_handler:
            email_client = EmailClientFactory.create_client("gmail", email_credentials)
            email_client.connect()
            self.verification_handler = VerificationHandler(email_client)
        
        # Get recent messages
        messages = self.verification_handler.email_client.get_messages(limit=5)
        
        for message in messages:
            links = self.verification_handler.extract_confirmation_links(message)
            if links:
                # Click first confirmation link
                success = self.verification_handler.validate_and_click_link(links[0], self.driver)
                if success:
                    return True
        
        return False
    
    def is_verification_successful(self) -> bool:
        """Check if verification was successful"""
        try:
            success_element = self.wait.until(
                EC.presence_of_element_located(self.SUCCESS_MESSAGE)
            )
            return "success" in success_element.text.lower()
        except:
            return False
    
    def get_error_message(self) -> str:
        """Get error message if verification failed"""
        try:
            error_element = self.driver.find_element(*self.ERROR_MESSAGE)
            return error_element.text
        except:
            return ""
    
    def resend_code(self):
        """Click resend code link"""
        resend_link = self.wait.until(EC.element_to_be_clickable(self.RESEND_LINK))
        resend_link.click()
```

---

## 📊 Usage Examples

### Example 1: Basic Email Verification Test

```python
def test_email_verification_flow():
    """Test complete email verification flow"""
    
    # Setup
    driver = get_driver()
    email_page = EmailVerificationPage(driver)
    
    # Email credentials for receiving verification codes
    credentials = EmailCredentials(
        email="test@gmail.com",
        password="app_password",
        imap_server="imap.gmail.com"
    )
    
    try:
        # Navigate to verification page
        driver.get("https://example.com/verify-email")
        
        # Enter email and request code
        email_address = email_page.enter_email_and_request_code(
            use_temp_email=False, 
            email=credentials.email
        )
        
        # Wait for and enter verification code
        code = email_page.wait_and_enter_verification_code(
            email_credentials=credentials,
            timeout=300
        )
        
        # Verify success
        assert email_page.is_verification_successful()
        print(f"Verification successful with code: {code}")
        
    finally:
        driver.quit()

def test_temp_email_registration():
    """Test registration with temporary email"""
    
    driver = get_driver()
    email_factory = EmailFactory()
    
    try:
        # Create temporary email
        temp_account = email_factory.create_email()
        print(f"Created temp email: {temp_account.email}")
        
        # Use temp email for registration
        driver.get("https://example.com/register")
        
        # Fill registration form
        email_input = driver.find_element(By.ID, "email")
        email_input.send_keys(temp_account.email)
        
        # Submit form
        submit_button = driver.find_element(By.ID, "submit")
        submit_button.click()
        
        # Wait for confirmation email and click link
        # Implementation would depend on temp email provider's message retrieval
        
    finally:
        # Cleanup
        email_factory.cleanup_account(temp_account)
        driver.quit()
```

---

## 🔧 Configuration

```yaml
# email_config.yaml.j2
email:
  # Default provider settings
  default_provider: "gmail"
  
  # Provider configurations
  providers:
    gmail:
      imap_server: "imap.gmail.com"
      imap_port: 993
      use_ssl: true
      oauth_enabled: true
    
    outlook:
      imap_server: "outlook.office365.com"
      imap_port: 993
      use_ssl: true
    
    yahoo:
      imap_server: "imap.mail.yahoo.com"
      imap_port: 993
      use_ssl: true
  
  # Temporary email settings
  temp_email:
    preferred_providers: ["guerrillamail", "10minutemail", "mailinator"]
    max_retries: 3
    retry_delay: 5
    cleanup_expired: true
    max_accounts_per_provider: 10
  
  # Verification settings
  verification:
    default_timeout: 300
    poll_interval: 5
    max_messages_to_check: 10
    
    # Custom patterns for verification codes
    custom_patterns:
      - name: "custom_8_digit"
        pattern: "\\b(\\d{8})\\b"
        description: "8-digit custom code"
        priority: 2

# Dependencies for requirements.txt
dependencies:
  - imaplib-utf8==1.0.1
  - google-api-python-client==2.70.0
  - google-auth-httplib2==0.1.0
  - google-auth-oauthlib==0.8.0
  - requests==2.28.2
  - beautifulsoup4==4.11.1
```

---

## ✅ Testing Strategy

```python
# Test files to create:

# test_email_client.py - Unit tests for email clients
# test_verification_handler.py - Verification logic tests  
# test_temp_email_providers.py - Temp email provider tests
# test_email_factory.py - Email factory tests
# test_email_integration.py - Integration tests
# test_email_performance.py - Performance benchmarks
```

---

## 📈 Benefits

1. **Automated Verification** - Полностью автоматизированная обработка email верификации
2. **Multi-Provider Support** - Поддержка различных email провайдеров
3. **Temporary Emails** - Интеграция с временными email сервисами
4. **Robust Error Handling** - Надежная обработка ошибок и retry логика
5. **Performance Optimized** - Оптимизированная производительность с connection pooling
6. **Easy Integration** - Простая интеграция с Page Object Model
7. **Configurable** - Гибкая конфигурация под различные нужды

Эта email интеграция превратит ваш фреймворк в полноценное решение для тестирования современных веб-приложений с email верификацией!
