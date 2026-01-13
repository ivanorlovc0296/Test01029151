#!/usr/bin/env python3
"""Test script to verify the configuration loads correctly"""

import sys
import os

# Add the parent directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from shadow_scanner.config import ScanConfig, ScanMode, settings

    print("✓ Successfully imported configuration modules")
    print(f"✓ Settings initialized successfully")
    print(f"✓ crypto_bot_token: {settings.crypto_bot_token[:10]}..." if settings.crypto_bot_token else "  crypto_bot_token: (not set)")
    print(f"✓ scan_mode: {settings.scan_mode}")
    print(f"✓ scan_timeout: {settings.scan_timeout}")
    print(f"✓ log_level: {settings.log_level}")
    print(f"✓ debug: {settings.debug}")

    # Test ScanConfig
    scan_config = ScanConfig(mode=ScanMode.NORMAL, timeout=30)
    print(f"✓ ScanConfig created: mode={scan_config.mode.value}, timeout={scan_config.timeout}")

    print("\n✓ All tests passed! Configuration is working correctly.")
    sys.exit(0)

except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
