#!/usr/bin/env python3
"""Test script to verify shadow_scanner imports correctly"""

import os
import sys

# Set environment variable
os.environ['CRYPTO_BOT_TOKEN'] = '513723:AARz2Sezn0XzE0qBZSw0edETjACjkA5lLFo'

try:
    from shadow_scanner.config import ScanConfig, ScanMode, settings

    print("✓ Successfully imported shadow_scanner.config")
    print(f"✓ crypto_bot_token: {settings.crypto_bot_token}")
    print(f"✓ scan_mode: {settings.scan_mode}")
    print(f"✓ ScanMode enum: {ScanMode.NORMAL.value}")

    # Create a ScanConfig instance
    config = ScanConfig(mode=ScanMode.FAST, timeout=60)
    print(f"✓ ScanConfig created with mode={config.mode.value}, timeout={config.timeout}")

    print("\n✓✓✓ All tests passed! Configuration is working correctly. ✓✓✓")

except Exception as e:
    print(f"✗ Error occurred: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
