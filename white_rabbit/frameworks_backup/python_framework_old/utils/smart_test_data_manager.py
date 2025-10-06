"""
Smart Test Data Management System
AI-powered test data generation, management, and validation
"""
import json
import yaml
import pandas as pd
import numpy as np
from faker import Faker
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass, asdict
from enum import Enum
import asyncio
import aiofiles
import hashlib
import random
from datetime import datetime, timedelta
import requests
from pydantic import BaseModel, ValidationError
import sqlalchemy
from sqlalchemy import create_engine, text
import redis
import pickle
import uuid


class DataType(Enum):
    STRING = "string"
    INTEGER = "integer"
    FLOAT = "float"
    BOOLEAN = "boolean"
    DATE = "date"
    DATETIME = "datetime"
    EMAIL = "email"
    PHONE = "phone"
    URL = "url"
    CUSTOM = "custom"


class DataSource(Enum):
    GENERATED = "generated"
    API = "api"
    DATABASE = "database"
    FILE = "file"
    CACHED = "cached"
    MOCK = "mock"


@dataclass
class DataField:
    name: str
    data_type: DataType
    required: bool = True
    unique: bool = False
    min_length: Optional[int] = None
    max_length: Optional[int] = None
    min_value: Optional[Union[int, float]] = None
    max_value: Optional[Union[int, float]] = None
    pattern: Optional[str] = None
    choices: Optional[List[Any]] = None
    default_value: Optional[Any] = None
    validation_rules: List[str] = None


@dataclass
class TestDataSet:
    name: str
    description: str
    fields: List[DataField]
    data_source: DataSource
    cache_duration: int = 3600  # seconds
    validation_schema: Optional[Dict[str, Any]] = None
    metadata: Dict[str, Any] = None


@dataclass
class DataGenerationResult:
    dataset_name: str
    records_generated: int
    generation_time: float
    data_quality_score: float
    validation_results: Dict[str, Any]
    sample_data: List[Dict[str, Any]]
    cache_key: str


class SmartTestDataManager:
    """
    Smart test data management with AI-powered generation and validation
    """
    
    def __init__(self, options: Dict[str, Any] = None):
        self.options = {
            "cache_enabled": True,
            "cache_backend": "redis",  # redis, memory, file
            "default_locale": "en_US",
            "enable_ai_validation": True,
            "data_quality_threshold": 0.95,
            "max_cache_size": 10000,
            "enable_data_lineage": True,
            ...options
        }
        
        # Initialize components
        self.faker = Faker(self.options["default_locale"])
        self.cache = self._setup_cache()
        self.data_sets = {}
        self.data_lineage = {}
        self.validation_rules = self._load_validation_rules()
        
        # Database connections
        self.db_connections = {}
        
        # API clients
        self.api_clients = {}
        
        # Data generation patterns
        self.generation_patterns = self._load_generation_patterns()
        
    def _setup_cache(self):
        """Setup caching backend"""
        try:
            if self.options["cache_backend"] == "redis":
                return redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
            elif self.options["cache_backend"] == "memory":
                return {}
            else:
                return None
        except Exception as e:
            print(f"Cache setup failed: {e}")
            return None
    
    def _load_validation_rules(self) -> Dict[str, Any]:
        """Load data validation rules"""
        return {
            "email": {
                "pattern": r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
                "validator": self._validate_email
            },
            "phone": {
                "pattern": r"^\+?[\d\s\-\(\)]{10,}$",
                "validator": self._validate_phone
            },
            "url": {
                "pattern": r"^https?://[^\s/$.?#].[^\s]*$",
                "validator": self._validate_url
            },
            "date": {
                "validator": self._validate_date
            },
            "integer": {
                "validator": self._validate_integer
            },
            "float": {
                "validator": self._validate_float
            }
        }
    
    def _load_generation_patterns(self) -> Dict[str, Any]:
        """Load data generation patterns"""
        return {
            "user_profile": {
                "fields": [
                    {"name": "first_name", "type": "string", "generator": "first_name"},
                    {"name": "last_name", "type": "string", "generator": "last_name"},
                    {"name": "email", "type": "email", "generator": "email"},
                    {"name": "phone", "type": "phone", "generator": "phone_number"},
                    {"name": "birth_date", "type": "date", "generator": "date_of_birth"},
                    {"name": "address", "type": "string", "generator": "address"},
                    {"name": "company", "type": "string", "generator": "company"}
                ]
            },
            "ecommerce_product": {
                "fields": [
                    {"name": "name", "type": "string", "generator": "product_name"},
                    {"name": "description", "type": "string", "generator": "text"},
                    {"name": "price", "type": "float", "generator": "price"},
                    {"name": "category", "type": "string", "generator": "category"},
                    {"name": "sku", "type": "string", "generator": "sku"},
                    {"name": "in_stock", "type": "boolean", "generator": "boolean"}
                ]
            },
            "api_request": {
                "fields": [
                    {"name": "endpoint", "type": "string", "generator": "url"},
                    {"name": "method", "type": "string", "choices": ["GET", "POST", "PUT", "DELETE"]},
                    {"name": "headers", "type": "dict", "generator": "headers"},
                    {"name": "body", "type": "dict", "generator": "json"}
                ]
            }
        }
    
    async def register_data_set(self, data_set: TestDataSet):
        """Register a new test data set"""
        self.data_sets[data_set.name] = data_set
        
        # Generate cache key
        cache_key = self._generate_cache_key(data_set)
        
        # Store data lineage
        if self.options["enable_data_lineage"]:
            self.data_lineage[data_set.name] = {
                "registered_at": datetime.now().isoformat(),
                "fields": [asdict(field) for field in data_set.fields],
                "cache_key": cache_key
            }
        
        print(f"Data set '{data_set.name}' registered successfully")
    
    async def generate_test_data(self, data_set_name: str, count: int = 1, 
                               options: Dict[str, Any] = None) -> DataGenerationResult:
        """Generate test data for a registered data set"""
        start_time = asyncio.get_event_loop().time()
        
        if data_set_name not in self.data_sets:
            raise ValueError(f"Data set '{data_set_name}' not found")
        
        data_set = self.data_sets[data_set_name]
        cache_key = self._generate_cache_key(data_set, count, options)
        
        # Check cache first
        if self.options["cache_enabled"] and self.cache:
            cached_data = await self._get_from_cache(cache_key)
            if cached_data:
                return cached_data
        
        # Generate new data
        generated_data = await self._generate_data_records(data_set, count, options)
        
        # Validate generated data
        validation_results = await self._validate_data(data_set, generated_data)
        
        # Calculate data quality score
        quality_score = self._calculate_quality_score(validation_results)
        
        # Create result
        result = DataGenerationResult(
            dataset_name=data_set_name,
            records_generated=len(generated_data),
            generation_time=asyncio.get_event_loop().time() - start_time,
            data_quality_score=quality_score,
            validation_results=validation_results,
            sample_data=generated_data[:5],  # First 5 records as sample
            cache_key=cache_key
        )
        
        # Cache the result
        if self.options["cache_enabled"] and self.cache:
            await self._save_to_cache(cache_key, result)
        
        return result
    
    async def _generate_data_records(self, data_set: TestDataSet, count: int, 
                                   options: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate individual data records"""
        records = []
        
        for i in range(count):
            record = {}
            unique_values = set()  # Track unique values for uniqueness validation
            
            for field in data_set.fields:
                try:
                    value = await self._generate_field_value(field, unique_values, options)
                    record[field.name] = value
                    
                    # Track unique values
                    if field.unique and value is not None:
                        unique_values.add(str(value))
                        
                except Exception as e:
                    print(f"Error generating field '{field.name}': {e}")
                    record[field.name] = field.default_value
            
            records.append(record)
        
        return records
    
    async def _generate_field_value(self, field: DataField, unique_values: set, 
                                  options: Dict[str, Any]) -> Any:
        """Generate value for a specific field"""
        
        # Handle custom choices
        if field.choices:
            return random.choice(field.choices)
        
        # Handle default value
        if field.default_value is not None:
            return field.default_value
        
        # Generate based on data type
        if field.data_type == DataType.STRING:
            return await self._generate_string_value(field, unique_values)
        elif field.data_type == DataType.INTEGER:
            return await self._generate_integer_value(field, unique_values)
        elif field.data_type == DataType.FLOAT:
            return await self._generate_float_value(field, unique_values)
        elif field.data_type == DataType.BOOLEAN:
            return random.choice([True, False])
        elif field.data_type == DataType.DATE:
            return self.faker.date_between(start_date='-30y', end_date='today').isoformat()
        elif field.data_type == DataType.DATETIME:
            return self.faker.date_time_between(start_date='-30y', end_date='now').isoformat()
        elif field.data_type == DataType.EMAIL:
            return await self._generate_unique_email(field, unique_values)
        elif field.data_type == DataType.PHONE:
            return self.faker.phone_number()
        elif field.data_type == DataType.URL:
            return self.faker.url()
        else:
            return None
    
    async def _generate_string_value(self, field: DataField, unique_values: set) -> str:
        """Generate string value with constraints"""
        # Use pattern if provided
        if field.pattern:
            return self.faker.regex(field.pattern)
        
        # Generate based on field name patterns
        field_name = field.name.lower()
        if 'name' in field_name:
            if 'first' in field_name:
                return self.faker.first_name()
            elif 'last' in field_name:
                return self.faker.last_name()
            else:
                return self.faker.name()
        elif 'address' in field_name:
            return self.faker.address()
        elif 'city' in field_name:
            return self.faker.city()
        elif 'country' in field_name:
            return self.faker.country()
        elif 'company' in field_name:
            return self.faker.company()
        elif 'product' in field_name:
            return self.faker.catch_phrase()
        elif 'description' in field_name or 'text' in field_name:
            return self.faker.text(max_nb_chars=200)
        else:
            # Generic string generation
            min_len = field.min_length or 5
            max_len = field.max_length or 20
            return self.faker.text(max_nb_chars=random.randint(min_len, max_len))
    
    async def _generate_integer_value(self, field: DataField, unique_values: set) -> int:
        """Generate integer value with constraints"""
        min_val = field.min_value or 1
        max_val = field.max_value or 1000
        
        # Handle uniqueness
        if field.unique:
            attempts = 0
            while attempts < 100:  # Prevent infinite loop
                value = random.randint(int(min_val), int(max_val))
                if str(value) not in unique_values:
                    return value
                attempts += 1
            # Fallback to timestamp-based unique value
            return int(time.time() * 1000) + random.randint(1, 1000)
        else:
            return random.randint(int(min_val), int(max_val))
    
    async def _generate_float_value(self, field: DataField, unique_values: set) -> float:
        """Generate float value with constraints"""
        min_val = field.min_value or 0.0
        max_val = field.max_value or 100.0
        
        # Generate with 2 decimal places
        value = round(random.uniform(min_val, max_val), 2)
        
        # Handle uniqueness
        if field.unique and str(value) in unique_values:
            value += random.uniform(0.01, 0.99)
        
        return value
    
    async def _generate_unique_email(self, field: DataField, unique_values: set) -> str:
        """Generate unique email address"""
        attempts = 0
        while attempts < 100:
            email = self.faker.email()
            if email not in unique_values:
                return email
            attempts += 1
        
        # Fallback to timestamp-based unique email
        timestamp = int(time.time())
        return f"user_{timestamp}_{random.randint(1000, 9999)}@example.com"
    
    async def _validate_data(self, data_set: TestDataSet, records: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Validate generated data"""
        validation_results = {
            "total_records": len(records),
            "valid_records": 0,
            "invalid_records": 0,
            "field_validations": {},
            "errors": []
        }
        
        for field in data_set.fields:
            field_validation = {
                "field_name": field.name,
                "total_values": len(records),
                "valid_values": 0,
                "invalid_values": 0,
                "validation_errors": []
            }
            
            for i, record in enumerate(records):
                value = record.get(field.name)
                is_valid, error_msg = await self._validate_field_value(field, value, records)
                
                if is_valid:
                    field_validation["valid_values"] += 1
                else:
                    field_validation["invalid_values"] += 1
                    field_validation["validation_errors"].append({
                        "record_index": i,
                        "error": error_msg
                    })
            
            validation_results["field_validations"][field.name] = field_validation
        
        # Calculate overall validation results
        total_valid = sum(fv["valid_values"] for fv in validation_results["field_validations"].values())
        total_values = len(records) * len(data_set.fields)
        
        validation_results["valid_records"] = total_valid
        validation_results["invalid_records"] = total_values - total_valid
        
        return validation_results
    
    async def _validate_field_value(self, field: DataField, value: Any, all_records: List[Dict[str, Any]]) -> Tuple[bool, str]:
        """Validate individual field value"""
        
        # Check required fields
        if field.required and (value is None or value == ""):
            return False, "Required field is empty"
        
        # Check uniqueness
        if field.unique and value is not None:
            duplicate_count = sum(1 for record in all_records if record.get(field.name) == value)
            if duplicate_count > 1:
                return False, f"Duplicate value found: {value}"
        
        # Type-specific validation
        if field.data_type in self.validation_rules:
            validator = self.validation_rules[field.data_type]["validator"]
            is_valid, error_msg = validator(value, field)
            if not is_valid:
                return False, error_msg
        
        # Length validation for strings
        if field.data_type == DataType.STRING and isinstance(value, str):
            if field.min_length and len(value) < field.min_length:
                return False, f"String too short: {len(value)} < {field.min_length}"
            if field.max_length and len(value) > field.max_length:
                return False, f"String too long: {len(value)} > {field.max_length}"
        
        # Range validation for numbers
        if field.data_type in [DataType.INTEGER, DataType.FLOAT] and isinstance(value, (int, float)):
            if field.min_value is not None and value < field.min_value:
                return False, f"Value too small: {value} < {field.min_value}"
            if field.max_value is not None and value > field.max_value:
                return False, f"Value too large: {value} > {field.max_value}"
        
        return True, ""
    
    def _validate_email(self, value: Any, field: DataField) -> Tuple[bool, str]:
        """Validate email format"""
        if not isinstance(value, str):
            return False, "Email must be a string"
        
        pattern = self.validation_rules["email"]["pattern"]
        if not re.match(pattern, value):
            return False, f"Invalid email format: {value}"
        
        return True, ""
    
    def _validate_phone(self, value: Any, field: DataField) -> Tuple[bool, str]:
        """Validate phone number format"""
        if not isinstance(value, str):
            return False, "Phone must be a string"
        
        pattern = self.validation_rules["phone"]["pattern"]
        if not re.match(pattern, value):
            return False, f"Invalid phone format: {value}"
        
        return True, ""
    
    def _validate_url(self, value: Any, field: DataField) -> Tuple[bool, str]:
        """Validate URL format"""
        if not isinstance(value, str):
            return False, "URL must be a string"
        
        pattern = self.validation_rules["url"]["pattern"]
        if not re.match(pattern, value):
            return False, f"Invalid URL format: {value}"
        
        return True, ""
    
    def _validate_date(self, value: Any, field: DataField) -> Tuple[bool, str]:
        """Validate date format"""
        if not isinstance(value, str):
            return False, "Date must be a string"
        
        try:
            datetime.fromisoformat(value.replace('Z', '+00:00'))
            return True, ""
        except ValueError:
            return False, f"Invalid date format: {value}"
    
    def _validate_integer(self, value: Any, field: DataField) -> Tuple[bool, str]:
        """Validate integer value"""
        if not isinstance(value, int):
            return False, "Value must be an integer"
        return True, ""
    
    def _validate_float(self, value: Any, field: DataField) -> Tuple[bool, str]:
        """Validate float value"""
        if not isinstance(value, (int, float)):
            return False, "Value must be a number"
        return True, ""
    
    def _calculate_quality_score(self, validation_results: Dict[str, Any]) -> float:
        """Calculate overall data quality score"""
        total_values = validation_results["total_records"] * len(validation_results["field_validations"])
        valid_values = validation_results["valid_records"]
        
        if total_values == 0:
            return 0.0
        
        return valid_values / total_values
    
    def _generate_cache_key(self, data_set: TestDataSet, count: int = None, options: Dict[str, Any] = None) -> str:
        """Generate unique cache key for data set"""
        key_data = {
            "name": data_set.name,
            "fields": [asdict(field) for field in data_set.fields],
            "count": count,
            "options": options or {}
        }
        
        key_string = json.dumps(key_data, sort_keys=True)
        return hashlib.md5(key_string.encode()).hexdigest()
    
    async def _get_from_cache(self, cache_key: str) -> Optional[DataGenerationResult]:
        """Get data from cache"""
        if not self.cache:
            return None
        
        try:
            if isinstance(self.cache, dict):
                cached_data = self.cache.get(cache_key)
            else:
                cached_data = self.cache.get(cache_key)
            
            if cached_data:
                if isinstance(self.cache, dict):
                    return cached_data
                else:
                    return pickle.loads(cached_data)
            
        except Exception as e:
            print(f"Error retrieving from cache: {e}")
        
        return None
    
    async def _save_to_cache(self, cache_key: str, result: DataGenerationResult):
        """Save data to cache"""
        if not self.cache:
            return
        
        try:
            if isinstance(self.cache, dict):
                self.cache[cache_key] = result
            else:
                self.cache.setex(cache_key, 3600, pickle.dumps(result))  # 1 hour TTL
            
        except Exception as e:
            print(f"Error saving to cache: {e}")
    
    async def import_data_from_file(self, file_path: str, data_set_name: str) -> DataGenerationResult:
        """Import test data from file"""
        try:
            # Determine file format and load data
            if file_path.endswith('.json'):
                with open(file_path, 'r') as f:
                    data = json.load(f)
            elif file_path.endswith('.yaml') or file_path.endswith('.yml'):
                with open(file_path, 'r') as f:
                    data = yaml.safe_load(f)
            elif file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
                data = df.to_dict('records')
            else:
                raise ValueError(f"Unsupported file format: {file_path}")
            
            # Create data set from imported data
            if isinstance(data, list) and len(data) > 0:
                # Infer schema from first record
                sample_record = data[0]
                fields = []
                
                for key, value in sample_record.items():
                    data_type = self._infer_data_type(value)
                    field = DataField(
                        name=key,
                        data_type=data_type,
                        required=True
                    )
                    fields.append(field)
                
                data_set = TestDataSet(
                    name=data_set_name,
                    description=f"Imported from {file_path}",
                    fields=fields,
                    data_source=DataSource.FILE
                )
                
                # Register and validate
                await self.register_data_set(data_set)
                
                # Validate imported data
                validation_results = await self._validate_data(data_set, data)
                quality_score = self._calculate_quality_score(validation_results)
                
                return DataGenerationResult(
                    dataset_name=data_set_name,
                    records_generated=len(data),
                    generation_time=0.0,
                    data_quality_score=quality_score,
                    validation_results=validation_results,
                    sample_data=data[:5],
                    cache_key=""
                )
            else:
                raise ValueError("File must contain a list of records")
                
        except Exception as e:
            print(f"Error importing data from file: {e}")
            raise
    
    def _infer_data_type(self, value: Any) -> DataType:
        """Infer data type from value"""
        if isinstance(value, str):
            if '@' in value and '.' in value:
                return DataType.EMAIL
            elif value.startswith('http'):
                return DataType.URL
            elif re.match(r'^\d{4}-\d{2}-\d{2}', value):
                return DataType.DATE
            else:
                return DataType.STRING
        elif isinstance(value, int):
            return DataType.INTEGER
        elif isinstance(value, float):
            return DataType.FLOAT
        elif isinstance(value, bool):
            return DataType.BOOLEAN
        else:
            return DataType.STRING
    
    async def export_data(self, data_set_name: str, file_path: str, format: str = "json"):
        """Export test data to file"""
        if data_set_name not in self.data_sets:
            raise ValueError(f"Data set '{data_set_name}' not found")
        
        # Generate fresh data
        result = await self.generate_test_data(data_set_name, 100)  # Default 100 records
        
        # Export based on format
        if format.lower() == "json":
            with open(file_path, 'w') as f:
                json.dump(result.sample_data, f, indent=2)
        elif format.lower() == "csv":
            df = pd.DataFrame(result.sample_data)
            df.to_csv(file_path, index=False)
        elif format.lower() == "yaml":
            with open(file_path, 'w') as f:
                yaml.dump(result.sample_data, f, default_flow_style=False)
        else:
            raise ValueError(f"Unsupported export format: {format}")
        
        print(f"Data exported to {file_path}")
    
    def get_data_lineage(self, data_set_name: str) -> Dict[str, Any]:
        """Get data lineage information"""
        return self.data_lineage.get(data_set_name, {})
    
    def cleanup_cache(self):
        """Clean up cache storage"""
        if self.cache:
            if isinstance(self.cache, dict):
                self.cache.clear()
            else:
                self.cache.flushdb()
        
        print("Cache cleaned up")
    
    def generate_data_report(self) -> Dict[str, Any]:
        """Generate comprehensive data management report"""
        report = {
            "summary": {
                "total_data_sets": len(self.data_sets),
                "cache_enabled": self.options["cache_enabled"],
                "cache_backend": self.options["cache_backend"],
                "data_lineage_enabled": self.options["enable_data_lineage"]
            },
            "data_sets": {
                name: {
                    "description": ds.description,
                    "field_count": len(ds.fields),
                    "data_source": ds.data_source.value,
                    "cache_duration": ds.cache_duration
                }
                for name, ds in self.data_sets.items()
            },
            "data_lineage": self.data_lineage,
            "generation_patterns": list(self.generation_patterns.keys()),
            "validation_rules": list(self.validation_rules.keys())
        }
        
        return report
