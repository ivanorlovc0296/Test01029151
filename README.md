# Shadow Scanner

Security scanning and monitoring tool with configurable settings.

## Overview

Shadow Scanner is a Python-based security scanning tool that uses Pydantic for configuration management. This project provides a flexible configuration system that loads settings from environment variables.

## Fixed Issues

### Pydantic Validation Error

**Issue**: The application was failing with the following error:
```
pydantic_core._pydantic_core.ValidationError: 1 validation error for Settings
crypto_bot_token
Extra inputs are not permitted [type=extra_forbidden, input_value='...', input_type=str]
```

**Root Cause**:
- The `crypto_bot_token` field was not defined in the `Settings` class
- The Pydantic model configuration had `extra='forbid'`, which rejected any undefined fields

**Solution**:
1. Added `crypto_bot_token` field to the `Settings` class with proper type hints and Field configuration
2. Changed model configuration from `extra='forbid'` to `extra='ignore'` to be more flexible with environment variables
3. Added comprehensive field definitions for all expected configuration options

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file based on `.env.example`:
```bash
cp .env.example .env
```

3. Configure your environment variables in `.env`

## Configuration

The application uses Pydantic Settings for configuration management. All settings can be configured via environment variables:

### Bot Configuration
- `CRYPTO_BOT_TOKEN`: Crypto bot token for authentication

### API Configuration
- `API_KEY`: API key for external services
- `API_URL`: API base URL (default: https://api.example.com)

### Scan Configuration
- `SCAN_MODE`: Scan mode - fast, normal, or deep (default: normal)
- `SCAN_TIMEOUT`: Scan timeout in seconds (default: 30)

### Database Configuration
- `DATABASE_URL`: Database connection URL

### Application Configuration
- `DEBUG`: Enable debug mode (default: false)
- `LOG_LEVEL`: Logging level (default: INFO)

## Usage

```python
from shadow_scanner.config import ScanConfig, ScanMode, settings

# Access settings
print(settings.crypto_bot_token)
print(settings.scan_mode)

# Create scan configuration
scan_config = ScanConfig(
    mode=ScanMode.FAST,
    timeout=60,
    retries=3
)
```

## Testing

Run the test script to verify the configuration:
```bash
python3 shadow_scanner/test_import.py
```

## Project Structure

```
.
├── shadow_scanner/
│   ├── __init__.py
│   └── shadow_scanner/
│       ├── __init__.py
│       ├── config.py
│       └── test_import.py
├── .env
├── .env.example
├── requirements.txt
├── test_config.py
└── README.md
```

## Key Changes

1. **Added `crypto_bot_token` field**: Properly defined the field in the Settings class with Pydantic Field configuration
2. **Changed validation mode**: Updated from `extra='forbid'` to `extra='ignore'` to be more permissive with additional environment variables
3. **Comprehensive configuration**: Added all common configuration fields with proper defaults and descriptions
4. **Type safety**: Used proper type hints and Pydantic validation for all fields

## Requirements

- Python 3.10+
- pydantic >= 2.0.0
- pydantic-settings >= 2.0.0
- python-dotenv >= 1.0.0
