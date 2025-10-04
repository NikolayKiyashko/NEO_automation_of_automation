"""
Data management utility for test automation
Handles test data loading, generation, and management
"""

import json
import yaml
import csv
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from faker import Faker
from .config import Config
from .logger import Logger


class DataManager:
    """
    Manages test data for automation testing
    Provides data loading, generation, and validation capabilities
    """

    def __init__(self, data_path: str = None):
        """
        Initialize data manager

        Args:
            data_path: Path to test data directory
        """
        self.config = Config()
        self.logger = Logger("DataManager")
        self.fake = Faker()

        # Set up data directory
        self.data_path = Path(
            data_path or self.config.get("TEST_DATA_PATH", "test_data")
        )
        self.data_path.mkdir(parents=True, exist_ok=True)

        # Create subdirectories
        self.json_dir = self.data_path / "json"
        self.yaml_dir = self.data_path / "yaml"
        self.csv_dir = self.data_path / "csv"
        self.excel_dir = self.data_path / "excel"
        self.credentials_dir = self.data_path / "credentials"
        self.fixtures_dir = self.data_path / "fixtures"

        for directory in [
            self.json_dir,
            self.yaml_dir,
            self.csv_dir,
            self.excel_dir,
            self.credentials_dir,
            self.fixtures_dir,
        ]:
            directory.mkdir(exist_ok=True)

    # =============================================================================
    # DATA LOADING METHODS
    # =============================================================================

    def load_json(self, filename: str, subdirectory: str = None) -> Dict[str, Any]:
        """
        Load data from JSON file

        Args:
            filename: JSON filename
            subdirectory: Subdirectory within data path

        Returns:
            Dict: Loaded JSON data
        """
        try:
            file_path = self._get_file_path(filename, subdirectory or "json")

            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.logger.debug(f"Loaded JSON data from: {file_path}")
            return data

        except Exception as e:
            self.logger.error(f"Failed to load JSON data from {filename}: {e}")
            raise

    def load_yaml(self, filename: str, subdirectory: str = None) -> Dict[str, Any]:
        """
        Load data from YAML file

        Args:
            filename: YAML filename
            subdirectory: Subdirectory within data path

        Returns:
            Dict: Loaded YAML data
        """
        try:
            file_path = self._get_file_path(filename, subdirectory or "yaml")

            with open(file_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)

            self.logger.debug(f"Loaded YAML data from: {file_path}")
            return data

        except Exception as e:
            self.logger.error(f"Failed to load YAML data from {filename}: {e}")
            raise

    def load_csv(self, filename: str, subdirectory: str = None) -> List[Dict[str, Any]]:
        """
        Load data from CSV file

        Args:
            filename: CSV filename
            subdirectory: Subdirectory within data path

        Returns:
            List[Dict]: List of CSV records
        """
        try:
            file_path = self._get_file_path(filename, subdirectory or "csv")

            data = []
            with open(file_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    data.append(row)

            self.logger.debug(f"Loaded CSV data from: {file_path}")
            return data

        except Exception as e:
            self.logger.error(f"Failed to load CSV data from {filename}: {e}")
            raise

    def load_credentials(self, filename: str = "credentials.json") -> Dict[str, Any]:
        """
        Load credentials from secure file

        Args:
            filename: Credentials filename

        Returns:
            Dict: Loaded credentials
        """
        try:
            file_path = self.credentials_dir / filename

            if not file_path.exists():
                self.logger.warning(f"Credentials file not found: {file_path}")
                return {}

            with open(file_path, "r", encoding="utf-8") as f:
                credentials = json.load(f)

            self.logger.debug(f"Loaded credentials from: {file_path}")
            return credentials

        except Exception as e:
            self.logger.error(f"Failed to load credentials from {filename}: {e}")
            raise

    def load_fixture(self, filename: str) -> Dict[str, Any]:
        """
        Load test fixture data

        Args:
            filename: Fixture filename

        Returns:
            Dict: Loaded fixture data
        """
        try:
            file_path = self.fixtures_dir / filename

            if file_path.suffix == ".json":
                return self.load_json(filename, "fixtures")
            elif file_path.suffix in [".yml", ".yaml"]:
                return self.load_yaml(filename, "fixtures")
            else:
                raise ValueError(f"Unsupported fixture file format: {file_path.suffix}")

        except Exception as e:
            self.logger.error(f"Failed to load fixture {filename}: {e}")
            raise

    # =============================================================================
    # DATA SAVING METHODS
    # =============================================================================

    def save_json(
        self, data: Dict[str, Any], filename: str, subdirectory: str = None
    ) -> str:
        """
        Save data to JSON file

        Args:
            data: Data to save
            filename: JSON filename
            subdirectory: Subdirectory within data path

        Returns:
            str: Path to saved file
        """
        try:
            file_path = self._get_file_path(filename, subdirectory or "json")

            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            self.logger.debug(f"Saved JSON data to: {file_path}")
            return str(file_path)

        except Exception as e:
            self.logger.error(f"Failed to save JSON data to {filename}: {e}")
            raise

    def save_yaml(
        self, data: Dict[str, Any], filename: str, subdirectory: str = None
    ) -> str:
        """
        Save data to YAML file

        Args:
            data: Data to save
            filename: YAML filename
            subdirectory: Subdirectory within data path

        Returns:
            str: Path to saved file
        """
        try:
            file_path = self._get_file_path(filename, subdirectory or "yaml")

            with open(file_path, "w", encoding="utf-8") as f:
                yaml.dump(data, f, default_flow_style=False, allow_unicode=True)

            self.logger.debug(f"Saved YAML data to: {file_path}")
            return str(file_path)

        except Exception as e:
            self.logger.error(f"Failed to save YAML data to {filename}: {e}")
            raise

    def save_csv(
        self, data: List[Dict[str, Any]], filename: str, subdirectory: str = None
    ) -> str:
        """
        Save data to CSV file

        Args:
            data: Data to save
            filename: CSV filename
            subdirectory: Subdirectory within data path

        Returns:
            str: Path to saved file
        """
        try:
            file_path = self._get_file_path(filename, subdirectory or "csv")

            if not data:
                self.logger.warning("No data to save to CSV")
                return str(file_path)

            fieldnames = data[0].keys()
            with open(file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)

            self.logger.debug(f"Saved CSV data to: {file_path}")
            return str(file_path)

        except Exception as e:
            self.logger.error(f"Failed to save CSV data to {filename}: {e}")
            raise

    # =============================================================================
    # DATA GENERATION METHODS
    # =============================================================================

    def generate_user_data(self, count: int = 1) -> List[Dict[str, Any]]:
        """
        Generate fake user data

        Args:
            count: Number of users to generate

        Returns:
            List[Dict]: Generated user data
        """
        try:
            users = []
            for _ in range(count):
                user = {
                    "first_name": self.fake.first_name(),
                    "last_name": self.fake.last_name(),
                    "email": self.fake.email(),
                    "phone": self.fake.phone_number(),
                    "address": self.fake.address(),
                    "city": self.fake.city(),
                    "state": self.fake.state(),
                    "zip_code": self.fake.zipcode(),
                    "country": self.fake.country(),
                    "username": self.fake.user_name(),
                    "password": self.fake.password(),
                    "date_of_birth": self.fake.date_of_birth().isoformat(),
                    "company": self.fake.company(),
                    "job_title": self.fake.job(),
                    "website": self.fake.url(),
                }
                users.append(user)

            self.logger.debug(f"Generated {count} user records")
            return users

        except Exception as e:
            self.logger.error(f"Failed to generate user data: {e}")
            raise

    def generate_product_data(self, count: int = 1) -> List[Dict[str, Any]]:
        """
        Generate fake product data

        Args:
            count: Number of products to generate

        Returns:
            List[Dict]: Generated product data
        """
        try:
            products = []
            for _ in range(count):
                product = {
                    "name": self.fake.catch_phrase(),
                    "description": self.fake.text(max_nb_chars=200),
                    "price": round(
                        self.fake.pyfloat(min_value=1, max_value=1000, right_digits=2),
                        2,
                    ),
                    "category": self.fake.word(),
                    "sku": self.fake.bothify(text="???-###-???"),
                    "brand": self.fake.company(),
                    "weight": round(
                        self.fake.pyfloat(min_value=0.1, max_value=50, right_digits=2),
                        2,
                    ),
                    "dimensions": f"{self.fake.pyint(min_value=1, max_value=100)}x{self.fake.pyint(min_value=1, max_value=100)}x{self.fake.pyint(min_value=1, max_value=100)}",
                    "color": self.fake.color_name(),
                    "material": self.fake.word(),
                    "in_stock": self.fake.boolean(),
                    "quantity": self.fake.pyint(min_value=0, max_value=1000),
                    "rating": round(
                        self.fake.pyfloat(min_value=1, max_value=5, right_digits=1), 1
                    ),
                    "reviews_count": self.fake.pyint(min_value=0, max_value=1000),
                }
                products.append(product)

            self.logger.debug(f"Generated {count} product records")
            return products

        except Exception as e:
            self.logger.error(f"Failed to generate product data: {e}")
            raise

    def generate_order_data(self, count: int = 1) -> List[Dict[str, Any]]:
        """
        Generate fake order data

        Args:
            count: Number of orders to generate

        Returns:
            List[Dict]: Generated order data
        """
        try:
            orders = []
            for _ in range(count):
                order = {
                    "order_id": self.fake.bothify(text="ORD-####-????"),
                    "customer_email": self.fake.email(),
                    "order_date": self.fake.date_time_between(
                        start_date="-1y", end_date="now"
                    ).isoformat(),
                    "status": self.fake.random_element(
                        elements=(
                            "pending",
                            "processing",
                            "shipped",
                            "delivered",
                            "cancelled",
                        )
                    ),
                    "total_amount": round(
                        self.fake.pyfloat(min_value=10, max_value=1000, right_digits=2),
                        2,
                    ),
                    "currency": self.fake.currency_code(),
                    "shipping_address": self.fake.address(),
                    "billing_address": self.fake.address(),
                    "payment_method": self.fake.random_element(
                        elements=("credit_card", "paypal", "bank_transfer", "cash")
                    ),
                    "tracking_number": self.fake.bothify(text="TRK-########"),
                    "notes": self.fake.text(max_nb_chars=100),
                }
                orders.append(order)

            self.logger.debug(f"Generated {count} order records")
            return orders

        except Exception as e:
            self.logger.error(f"Failed to generate order data: {e}")
            raise

    def generate_api_data(self, endpoint: str, count: int = 1) -> List[Dict[str, Any]]:
        """
        Generate fake API data based on endpoint

        Args:
            endpoint: API endpoint name
            count: Number of records to generate

        Returns:
            List[Dict]: Generated API data
        """
        try:
            data = []

            if "user" in endpoint.lower():
                data = self.generate_user_data(count)
            elif "product" in endpoint.lower():
                data = self.generate_product_data(count)
            elif "order" in endpoint.lower():
                data = self.generate_order_data(count)
            else:
                # Generic data generation
                for _ in range(count):
                    record = {
                        "id": self.fake.uuid4(),
                        "name": self.fake.word(),
                        "description": self.fake.text(max_nb_chars=100),
                        "created_at": self.fake.date_time().isoformat(),
                        "updated_at": self.fake.date_time().isoformat(),
                        "active": self.fake.boolean(),
                    }
                    data.append(record)

            self.logger.debug(f"Generated {count} API records for endpoint: {endpoint}")
            return data

        except Exception as e:
            self.logger.error(f"Failed to generate API data for {endpoint}: {e}")
            raise

    # =============================================================================
    # DATA VALIDATION METHODS
    # =============================================================================

    def validate_user_data(self, user_data: Dict[str, Any]) -> bool:
        """
        Validate user data structure

        Args:
            user_data: User data to validate

        Returns:
            bool: True if valid
        """
        try:
            required_fields = ["first_name", "last_name", "email"]

            for field in required_fields:
                if field not in user_data:
                    self.logger.error(f"Missing required field: {field}")
                    return False

                if not user_data[field]:
                    self.logger.error(f"Empty required field: {field}")
                    return False

            # Validate email format
            email = user_data["email"]
            if "@" not in email or "." not in email.split("@")[1]:
                self.logger.error(f"Invalid email format: {email}")
                return False

            self.logger.debug("User data validation passed")
            return True

        except Exception as e:
            self.logger.error(f"User data validation failed: {e}")
            return False

    def validate_product_data(self, product_data: Dict[str, Any]) -> bool:
        """
        Validate product data structure

        Args:
            product_data: Product data to validate

        Returns:
            bool: True if valid
        """
        try:
            required_fields = ["name", "price", "category"]

            for field in required_fields:
                if field not in product_data:
                    self.logger.error(f"Missing required field: {field}")
                    return False

                if not product_data[field]:
                    self.logger.error(f"Empty required field: {field}")
                    return False

            # Validate price
            price = product_data["price"]
            if not isinstance(price, (int, float)) or price <= 0:
                self.logger.error(f"Invalid price: {price}")
                return False

            self.logger.debug("Product data validation passed")
            return True

        except Exception as e:
            self.logger.error(f"Product data validation failed: {e}")
            return False

    # =============================================================================
    # UTILITY METHODS
    # =============================================================================

    def _get_file_path(self, filename: str, subdirectory: str) -> Path:
        """
        Get full file path

        Args:
            filename: Filename
            subdirectory: Subdirectory name

        Returns:
            Path: Full file path
        """
        subdir_path = self.data_path / subdirectory
        subdir_path.mkdir(exist_ok=True)
        return subdir_path / filename

    def get_data_files(self, subdirectory: str = None) -> List[str]:
        """
        Get list of data files

        Args:
            subdirectory: Subdirectory to search (optional)

        Returns:
            List[str]: List of data files
        """
        try:
            if subdirectory:
                search_dir = self.data_path / subdirectory
            else:
                search_dir = self.data_path

            files = []
            for file_path in search_dir.rglob("*"):
                if file_path.is_file():
                    files.append(str(file_path.relative_to(self.data_path)))

            return sorted(files)

        except Exception as e:
            self.logger.error(f"Failed to get data files: {e}")
            return []

    def cleanup_old_data(self, days_to_keep: int = 30) -> int:
        """
        Clean up old data files

        Args:
            days_to_keep: Number of days to keep data files

        Returns:
            int: Number of files deleted
        """
        try:
            deleted_count = 0
            cutoff_time = datetime.now().timestamp() - (days_to_keep * 24 * 60 * 60)

            for file_path in self.data_path.rglob("*"):
                if file_path.is_file() and file_path.stat().st_mtime < cutoff_time:
                    file_path.unlink()
                    deleted_count += 1

            self.logger.info(f"Cleaned up {deleted_count} old data files")
            return deleted_count

        except Exception as e:
            self.logger.error(f"Failed to cleanup old data: {e}")
            return 0

    def get_data_stats(self) -> Dict[str, Any]:
        """
        Get data directory statistics

        Returns:
            Dict: Data statistics
        """
        try:
            stats = {
                "total_files": 0,
                "by_type": {},
                "total_size_mb": 0,
                "by_directory": {},
            }

            for file_path in self.data_path.rglob("*"):
                if file_path.is_file():
                    stats["total_files"] += 1

                    # Get file size
                    file_size = file_path.stat().st_size
                    stats["total_size_mb"] += file_size / (1024 * 1024)

                    # Count by file type
                    file_ext = file_path.suffix.lower()
                    if file_ext in stats["by_type"]:
                        stats["by_type"][file_ext] += 1
                    else:
                        stats["by_type"][file_ext] = 1

                    # Count by directory
                    rel_path = file_path.relative_to(self.data_path)
                    dir_name = str(rel_path.parent)
                    if dir_name in stats["by_directory"]:
                        stats["by_directory"][dir_name] += 1
                    else:
                        stats["by_directory"][dir_name] = 1

            # Round total size
            stats["total_size_mb"] = round(stats["total_size_mb"], 2)

            return stats

        except Exception as e:
            self.logger.error(f"Failed to get data stats: {e}")
            return {}




