"""
NEO Core - Authentication Handler
Handles various authentication methods and session management
"""

import asyncio
import logging
import json
from typing import Dict, Any, Optional, List, Tuple
from playwright.async_api import Page

logger = logging.getLogger(__name__)


class AuthHandler:
    """
    Handles authentication for web applications
    Supports various authentication methods and session management
    """

    def __init__(self):
        self.auth_methods = {
            "form_login": self._handle_form_login,
            "oauth": self._handle_oauth,
            "basic_auth": self._handle_basic_auth,
            "api_key": self._handle_api_key,
            "custom": self._handle_custom_auth
        }
        self.session_data = {}

    async def handle_authentication(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """
        Handle authentication based on provided credentials

        Args:
            page: Playwright page object
            credentials: Authentication credentials and configuration

        Returns:
            bool: True if authentication successful, False otherwise
        """
        auth_type = credentials.get("type", "form_login")
        logger.info(f"Handling authentication type: {auth_type}")

        try:
            if auth_type in self.auth_methods:
                success = await self.auth_methods[auth_type](page, credentials)
                if success:
                    await self._save_session_data(page, credentials)
                return success
            else:
                logger.error(f"Unsupported authentication type: {auth_type}")
                return False

        except Exception as e:
            logger.error(f"Authentication failed: {e}")
            return False

    async def _handle_form_login(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle form-based login authentication"""
        try:
            username_field = credentials.get("username_field", "username")
            password_field = credentials.get("password_field", "password")
            submit_button = credentials.get("submit_button", "input[type='submit']")
            username = credentials.get("username")
            password = credentials.get("password")

            if not username or not password:
                logger.error("Username or password not provided")
                return False

            # Wait for login form to load
            await page.wait_for_selector(f"input[name='{username_field}'], input[id='{username_field}']", timeout=10000)

            # Fill username
            await page.fill(f"input[name='{username_field}'], input[id='{username_field}']", username)

            # Fill password
            await page.fill(f"input[name='{password_field}'], input[id='{password_field}']", password)

            # Submit form
            await page.click(submit_button)

            # Wait for navigation or success indicator
            await page.wait_for_load_state('networkidle')

            # Check if login was successful
            success = await self._check_login_success(page, credentials)

            if success:
                logger.info("Form login successful")
            else:
                logger.warning("Form login may have failed")

            return success

        except Exception as e:
            logger.error(f"Form login failed: {e}")
            return False

    async def _handle_oauth(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle OAuth authentication"""
        try:
            provider = credentials.get("provider", "google")
            client_id = credentials.get("client_id")
            client_secret = credentials.get("client_secret")

            if not client_id:
                logger.error("OAuth client_id not provided")
                return False

            # Navigate to OAuth provider
            oauth_url = self._get_oauth_url(provider, client_id, credentials)
            await page.goto(oauth_url)

            # Wait for OAuth page to load
            await page.wait_for_load_state('networkidle')

            # Handle OAuth flow based on provider
            if provider == "google":
                return await self._handle_google_oauth(page, credentials)
            elif provider == "github":
                return await self._handle_github_oauth(page, credentials)
            elif provider == "microsoft":
                return await self._handle_microsoft_oauth(page, credentials)
            else:
                logger.error(f"Unsupported OAuth provider: {provider}")
                return False

        except Exception as e:
            logger.error(f"OAuth authentication failed: {e}")
            return False

    async def _handle_basic_auth(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle HTTP Basic Authentication"""
        try:
            username = credentials.get("username")
            password = credentials.get("password")

            if not username or not password:
                logger.error("Username or password not provided for basic auth")
                return False

            # Set up basic auth
            await page.set_extra_http_headers({
                "Authorization": f"Basic {self._encode_basic_auth(username, password)}"
            })

            # Navigate to protected page
            url = credentials.get("url")
            if url:
                await page.goto(url)
                await page.wait_for_load_state('networkidle')

                # Check if authentication was successful
                return await self._check_login_success(page, credentials)

            return True

        except Exception as e:
            logger.error(f"Basic auth failed: {e}")
            return False

    async def _handle_api_key(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle API key authentication"""
        try:
            api_key = credentials.get("api_key")
            header_name = credentials.get("header_name", "X-API-Key")

            if not api_key:
                logger.error("API key not provided")
                return False

            # Set API key header
            await page.set_extra_http_headers({
                header_name: api_key
            })

            # Test API key by making a request
            url = credentials.get("test_url")
            if url:
                await page.goto(url)
                await page.wait_for_load_state('networkidle')

                # Check if API key is valid
                return await self._check_api_key_valid(page, credentials)

            return True

        except Exception as e:
            logger.error(f"API key authentication failed: {e}")
            return False

    async def _handle_custom_auth(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle custom authentication methods"""
        try:
            auth_script = credentials.get("auth_script")
            if not auth_script:
                logger.error("Custom auth script not provided")
                return False

            # Execute custom authentication script
            result = await page.evaluate(auth_script)

            if result:
                logger.info("Custom authentication successful")
                return True
            else:
                logger.warning("Custom authentication failed")
                return False

        except Exception as e:
            logger.error(f"Custom authentication failed: {e}")
            return False

    async def _check_login_success(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Check if login was successful"""
        try:
            success_indicators = credentials.get("success_indicators", [])

            if not success_indicators:
                # Default success indicators
                success_indicators = [
                    "dashboard", "profile", "welcome", "logout", "account"
                ]

            # Check URL for success indicators
            current_url = page.url.lower()
            for indicator in success_indicators:
                if indicator.lower() in current_url:
                    return True

            # Check page content for success indicators
            page_content = await page.content()
            for indicator in success_indicators:
                if indicator.lower() in page_content.lower():
                    return True

            # Check for specific elements that indicate success
            success_selectors = credentials.get("success_selectors", [])
            for selector in success_selectors:
                try:
                    element = await page.query_selector(selector)
                    if element:
                        return True
                except:
                    continue

            return False

        except Exception as e:
            logger.error(f"Error checking login success: {e}")
            return False

    async def _check_api_key_valid(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Check if API key is valid"""
        try:
            # Check for error indicators
            error_indicators = [
                "unauthorized", "forbidden", "invalid", "error", "401", "403"
            ]

            page_content = await page.content().lower()
            for indicator in error_indicators:
                if indicator in page_content:
                    return False

            # Check for success indicators
            success_indicators = credentials.get("success_indicators", ["data", "response", "success"])
            for indicator in success_indicators:
                if indicator.lower() in page_content:
                    return True

            return True

        except Exception as e:
            logger.error(f"Error checking API key validity: {e}")
            return False

    def _get_oauth_url(self, provider: str, client_id: str, credentials: Dict[str, Any]) -> str:
        """Get OAuth URL for the provider"""
        redirect_uri = credentials.get("redirect_uri", "http://localhost:8080/callback")
        scope = credentials.get("scope", "openid profile email")

        if provider == "google":
            return f"https://accounts.google.com/oauth/authorize?client_id={client_id}&redirect_uri={redirect_uri}&scope={scope}&response_type=code"
        elif provider == "github":
            return f"https://github.com/login/oauth/authorize?client_id={client_id}&redirect_uri={redirect_uri}&scope={scope}"
        elif provider == "microsoft":
            tenant = credentials.get("tenant", "common")
            return f"https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?client_id={client_id}&redirect_uri={redirect_uri}&scope={scope}&response_type=code"
        else:
            raise ValueError(f"Unsupported OAuth provider: {provider}")

    async def _handle_google_oauth(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle Google OAuth flow"""
        try:
            # Wait for Google OAuth page
            await page.wait_for_selector("input[type='email']", timeout=10000)

            # Fill email
            email = credentials.get("email")
            if email:
                await page.fill("input[type='email']", email)
                await page.click("#identifierNext")

                # Wait for password field
                await page.wait_for_selector("input[type='password']", timeout=10000)

                # Fill password
                password = credentials.get("password")
                if password:
                    await page.fill("input[type='password']", password)
                    await page.click("#passwordNext")

                    # Wait for redirect
                    await page.wait_for_load_state('networkidle')

                    return True

            return False

        except Exception as e:
            logger.error(f"Google OAuth failed: {e}")
            return False

    async def _handle_github_oauth(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle GitHub OAuth flow"""
        try:
            # Wait for GitHub OAuth page
            await page.wait_for_selector("input[name='login']", timeout=10000)

            # Fill username
            username = credentials.get("username")
            if username:
                await page.fill("input[name='login']", username)

                # Fill password
                password = credentials.get("password")
                if password:
                    await page.fill("input[name='password']", password)
                    await page.click("input[type='submit']")

                    # Wait for redirect
                    await page.wait_for_load_state('networkidle')

                    return True

            return False

        except Exception as e:
            logger.error(f"GitHub OAuth failed: {e}")
            return False

    async def _handle_microsoft_oauth(self, page: Page, credentials: Dict[str, Any]) -> bool:
        """Handle Microsoft OAuth flow"""
        try:
            # Wait for Microsoft OAuth page
            await page.wait_for_selector("input[type='email']", timeout=10000)

            # Fill email
            email = credentials.get("email")
            if email:
                await page.fill("input[type='email']", email)
                await page.click("input[type='submit']")

                # Wait for password field
                await page.wait_for_selector("input[type='password']", timeout=10000)

                # Fill password
                password = credentials.get("password")
                if password:
                    await page.fill("input[type='password']", password)
                    await page.click("input[type='submit']")

                    # Wait for redirect
                    await page.wait_for_load_state('networkidle')

                    return True

            return False

        except Exception as e:
            logger.error(f"Microsoft OAuth failed: {e}")
            return False

    async def _save_session_data(self, page: Page, credentials: Dict[str, Any]):
        """Save session data for reuse"""
        try:
            # Get cookies
            cookies = await page.context.cookies()

            # Get local storage
            local_storage = await page.evaluate("() => { return JSON.stringify(localStorage); }")

            # Get session storage
            session_storage = await page.evaluate("() => { return JSON.stringify(sessionStorage); }")

            # Save session data
            self.session_data[credentials.get("username", "default")] = {
                "cookies": cookies,
                "local_storage": json.loads(local_storage) if local_storage else {},
                "session_storage": json.loads(session_storage) if session_storage else {},
                "timestamp": asyncio.get_event_loop().time()
            }

            logger.info("Session data saved")

        except Exception as e:
            logger.error(f"Error saving session data: {e}")

    async def restore_session(self, page: Page, username: str = "default") -> bool:
        """Restore session from saved data"""
        try:
            if username not in self.session_data:
                logger.warning(f"No session data found for user: {username}")
                return False

            session_data = self.session_data[username]

            # Restore cookies
            if session_data.get("cookies"):
                await page.context.add_cookies(session_data["cookies"])

            # Restore local storage
            if session_data.get("local_storage"):
                for key, value in session_data["local_storage"].items():
                    await page.evaluate(f"localStorage.setItem('{key}', '{value}');")

            # Restore session storage
            if session_data.get("session_storage"):
                for key, value in session_data["session_storage"].items():
                    await page.evaluate(f"sessionStorage.setItem('{key}', '{value}');")

            logger.info(f"Session restored for user: {username}")
            return True

        except Exception as e:
            logger.error(f"Error restoring session: {e}")
            return False

    def _encode_basic_auth(self, username: str, password: str) -> str:
        """Encode credentials for basic auth"""
        import base64
        credentials = f"{username}:{password}"
        encoded = base64.b64encode(credentials.encode()).decode()
        return encoded

    def get_saved_sessions(self) -> List[str]:
        """Get list of saved session usernames"""
        return list(self.session_data.keys())

    def clear_session(self, username: str = None):
        """Clear session data"""
        if username:
            if username in self.session_data:
                del self.session_data[username]
                logger.info(f"Session cleared for user: {username}")
        else:
            self.session_data.clear()
            logger.info("All sessions cleared")

    def export_session_data(self, username: str = "default") -> Optional[Dict[str, Any]]:
        """Export session data for external use"""
        return self.session_data.get(username)

    def import_session_data(self, username: str, session_data: Dict[str, Any]):
        """Import session data from external source"""
        self.session_data[username] = session_data
        logger.info(f"Session data imported for user: {username}")
