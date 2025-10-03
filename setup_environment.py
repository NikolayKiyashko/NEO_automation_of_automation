#!/usr/bin/env python3
"""
NEO Framework - Environment Setup Script
Automatically sets up environment variables for all services
"""

import os
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional
import secrets
import string


class EnvironmentSetup:
    """Environment setup manager for NEO Framework"""

    def __init__(self):
        self.project_root = Path(__file__).parent
        self.services = [
            "neo-core",
            "neo-parser",
            "neo-generator",
            "neo-runner",
            "neo-ci",
            "neo-crawler",
        ]

    def generate_secret_key(self, length: int = 32) -> str:
        """Generate a secure secret key"""
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
        return "".join(secrets.choice(alphabet) for _ in range(length))

    def generate_jwt_secret(self, length: int = 64) -> str:
        """Generate a JWT secret"""
        return secrets.token_urlsafe(length)

    def generate_encryption_key(self, length: int = 32) -> str:
        """Generate an encryption key"""
        return secrets.token_hex(length)

    def copy_env_files(self, overwrite: bool = False) -> Dict[str, bool]:
        """Copy .env.example files to .env files"""
        results = {}

        # Global env file
        global_src = self.project_root / "env.example"
        global_dst = self.project_root / ".env"

        if global_dst.exists() and not overwrite:
            print(f"[SKIP] Global .env already exists: {global_dst}")
            results["global"] = False
        else:
            try:
                shutil.copy2(global_src, global_dst)
                print(f"[OK] Created global .env: {global_dst}")
                results["global"] = True
            except Exception as e:
                print(f"[ERROR] Failed to create global .env: {e}")
                results["global"] = False

        # Service-specific env files
        for service in self.services:
            service_dir = self.project_root / service
            src_file = service_dir / "env.example"
            dst_file = service_dir / ".env"

            if not src_file.exists():
                print(f"[WARNING] No env.example found for {service}")
                results[service] = False
                continue

            if dst_file.exists() and not overwrite:
                print(f"[SKIP] {service}/.env already exists")
                results[service] = False
            else:
                try:
                    shutil.copy2(src_file, dst_file)
                    print(f"[OK] Created {service}/.env")
                    results[service] = True
                except Exception as e:
                    print(f"[ERROR] Failed to create {service}/.env: {e}")
                    results[service] = False

        return results

    def update_secrets(self, env_file: Path) -> bool:
        """Update secret keys in an env file"""
        try:
            content = env_file.read_text(encoding="utf-8")

            # Generate new secrets
            secret_key = self.generate_secret_key(32)
            jwt_secret = self.generate_jwt_secret(64)
            encryption_key = self.generate_encryption_key(32)

            # Replace placeholder values
            content = content.replace(
                "your-secret-key-change-in-production", secret_key
            )
            content = content.replace("your-jwt-secret-key", jwt_secret)
            content = content.replace("your-encryption-key-32-chars", encryption_key)

            env_file.write_text(content, encoding="utf-8")
            return True

        except Exception as e:
            print(f"[ERROR] Failed to update secrets in {env_file}: {e}")
            return False

    def update_all_secrets(self) -> Dict[str, bool]:
        """Update secrets in all .env files"""
        results = {}

        # Global .env
        global_env = self.project_root / ".env"
        if global_env.exists():
            results["global"] = self.update_secrets(global_env)
        else:
            results["global"] = False

        # Service-specific .env files
        for service in self.services:
            service_env = self.project_root / service / ".env"
            if service_env.exists():
                results[service] = self.update_secrets(service_env)
            else:
                results[service] = False

        return results

    def validate_required_vars(self) -> Dict[str, List[str]]:
        """Validate that required environment variables are set"""
        required_vars = {
            "global": ["OPENAI_API_KEY"],
            "neo-core": ["OPENAI_API_KEY"],
            "neo-parser": ["STEALTH_MODE"],
            "neo-generator": ["GENERATOR_QUALITY"],
            "neo-runner": ["TEST_TIMEOUT"],
            "neo-ci": ["CI_ENABLED"],
            "neo-crawler": ["CRAWLER_MAX_PAGES"],
        }

        missing_vars = {}

        for service, vars_list in required_vars.items():
            missing = []

            if service == "global":
                env_file = self.project_root / ".env"
            else:
                env_file = self.project_root / service / ".env"

            if not env_file.exists():
                missing = vars_list
            else:
                content = env_file.read_text(encoding="utf-8")
                for var in vars_list:
                    if f"{var}=" not in content or f"{var}=sk-your-" in content:
                        missing.append(var)

            if missing:
                missing_vars[service] = missing

        return missing_vars

    def create_directories(self) -> bool:
        """Create necessary directories"""
        directories = [
            "data",
            "logs",
            "temp",
            "cache",
            "reports",
            "screenshots",
            "exports",
        ]

        try:
            for directory in directories:
                dir_path = self.project_root / directory
                dir_path.mkdir(exist_ok=True)
                print(f"[OK] Created directory: {directory}")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to create directories: {e}")
            return False

    def setup_gitignore(self) -> bool:
        """Update .gitignore to exclude .env files"""
        gitignore_file = self.project_root / ".gitignore"
        env_patterns = [
            "# Environment files",
            ".env",
            ".env.local",
            ".env.*.local",
            "*.env",
            "!env.example",
            "!*.env.example",
        ]

        try:
            if gitignore_file.exists():
                content = gitignore_file.read_text(encoding="utf-8")
            else:
                content = ""

            # Add env patterns if not already present
            for pattern in env_patterns:
                if pattern not in content:
                    content += f"\n{pattern}"

            gitignore_file.write_text(content, encoding="utf-8")
            print("[OK] Updated .gitignore")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to update .gitignore: {e}")
            return False

    def print_setup_summary(
        self,
        copy_results: Dict[str, bool],
        secret_results: Dict[str, bool],
        missing_vars: Dict[str, List[str]],
    ):
        """Print setup summary"""
        print("\n" + "=" * 60)
        print("NEO FRAMEWORK - ENVIRONMENT SETUP SUMMARY")
        print("=" * 60)

        print("\n[FILES CREATED]")
        for service, success in copy_results.items():
            status = "✓" if success else "✗"
            print(f"  {status} {service}/.env")

        print("\n[SECRETS UPDATED]")
        for service, success in secret_results.items():
            status = "✓" if success else "✗"
            print(f"  {status} {service} secrets")

        if missing_vars:
            print("\n[REQUIRED VARIABLES TO SET]")
            for service, vars_list in missing_vars.items():
                print(f"  {service}:")
                for var in vars_list:
                    print(f"    - {var}")

        print("\n[NEXT STEPS]")
        print("1. Edit .env files with your actual API keys and settings")
        print("2. Set OPENAI_API_KEY in global .env file")
        print("3. Configure other services as needed")
        print("4. Run: docker-compose up -d")
        print("5. Check service health: docker-compose ps")

        print("\n[IMPORTANT]")
        print("- Never commit .env files to version control")
        print("- Keep your API keys secure")
        print("- Use different configurations for dev/staging/prod")

    def run_setup(self, overwrite: bool = False) -> bool:
        """Run the complete environment setup"""
        print("NEO FRAMEWORK - ENVIRONMENT SETUP")
        print("=" * 40)

        # Step 1: Create directories
        print("\n[STEP 1] Creating directories...")
        if not self.create_directories():
            return False

        # Step 2: Copy env files
        print("\n[STEP 2] Copying environment files...")
        copy_results = self.copy_env_files(overwrite)

        # Step 3: Update secrets
        print("\n[STEP 3] Updating secret keys...")
        secret_results = self.update_all_secrets()

        # Step 4: Update gitignore
        print("\n[STEP 4] Updating .gitignore...")
        self.setup_gitignore()

        # Step 5: Validate required variables
        print("\n[STEP 5] Validating required variables...")
        missing_vars = self.validate_required_vars()

        # Step 6: Print summary
        self.print_setup_summary(copy_results, secret_results, missing_vars)

        return True


def main():
    """Main function"""
    import argparse

    parser = argparse.ArgumentParser(description="NEO Framework Environment Setup")
    parser.add_argument(
        "--overwrite", action="store_true", help="Overwrite existing .env files"
    )
    parser.add_argument(
        "--skip-secrets", action="store_true", help="Skip updating secret keys"
    )

    args = parser.parse_args()

    setup = EnvironmentSetup()

    try:
        success = setup.run_setup(overwrite=args.overwrite)
        if success:
            print("\n[SUCCESS] Environment setup completed!")
            sys.exit(0)
        else:
            print("\n[ERROR] Environment setup failed!")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n[INTERRUPTED] Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
